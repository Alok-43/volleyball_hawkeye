"""
Main pipeline for volleyball analytics system.
"""
import cv2
import numpy as np
import argparse
import os
from typing import List, Dict, Tuple, Optional

from utils.detector import VolleyballDetector
from utils.tracker import ByteTracker, Track
from utils.team_classifier import TeamClassifier
from utils.court_calibration import CourtCalibrator
from utils.tactical_map import TacticalMapRenderer


class VolleyballAnalyticsPipeline:
    """Complete end-to-end volleyball analytics pipeline."""
    
    def __init__(self, 
                 model_path: Optional[str] = None,
                 conf_threshold: float = 0.25,
                 output_width: int = 800,
                 output_height: int = 400):
        """
        Initialize pipeline.
        
        Args:
            model_path: Path to YOLOv8 model weights.
            conf_threshold: Detection confidence threshold.
            output_width: Tactical map width.
            output_height: Tactical map height.
        """
        self.detector = VolleyballDetector(model_path, conf_threshold)
        self.tracker = ByteTracker(track_thresh=conf_threshold)
        self.team_classifier = TeamClassifier()
        self.calibrator = CourtCalibrator(output_width, output_height)
        self.map_renderer = TacticalMapRenderer(output_width, output_height)
        
        # Store trajectories
        self.trajectories: Dict[int, List[Tuple[float, float]]] = {}
        self.team_assignments: Dict[int, int] = {}  # track_id -> team_id
        
        # Training data for team classifier
        self.training_frames: List[np.ndarray] = []
        self.training_detections: List[List[Dict]] = []
        self.team_classifier_trained = False
    
    def process_frame(self, frame: np.ndarray, frame_id: int) -> Tuple[np.ndarray, np.ndarray]:
        """
        Process a single frame.
        
        Args:
            frame: Input BGR frame.
            frame_id: Frame number.
            
        Returns:
            (annotated_frame, tactical_map) tuple.
        """
        # Detect objects
        detections = self.detector.detect_with_features(frame)
        
        # Update tracker
        tracks = self.tracker.update(detections)
        
        # Auto-calibrate court on first frame if needed
        if not self.calibrator.is_calibrated():
            self.calibrator.auto_calibrate(frame)
        
        # Train team classifier on early frames
        if not self.team_classifier_trained and frame_id < 30:
            self.training_frames.append(frame.copy())
            self.training_detections.append(detections)
            
            if frame_id == 29:  # Train after collecting 30 frames
                self.team_classifier.auto_train_from_detections(
                    self.training_frames, self.training_detections
                )
                self.team_classifier_trained = True
        
        # Annotate frame
        annotated_frame = self._annotate_frame(frame, tracks)
        
        # Build entity list for tactical map
        entities = []
        for track in tracks:
            # Project to court coordinates
            court_pos = self.calibrator.project_bbox_center(track.bbox)
            
            if court_pos is None:
                continue
            
            # Update trajectory
            if track.track_id not in self.trajectories:
                self.trajectories[track.track_id] = []
            self.trajectories[track.track_id].append(court_pos)
            
            # Limit trajectory length
            if len(self.trajectories[track.track_id]) > 100:
                self.trajectories[track.track_id] = self.trajectories[track.track_id][-100:]
            
            # Classify team for players
            if track.class_id == 0:  # Player
                if track.track_id not in self.team_assignments:
                    self.team_assignments[track.track_id] = self.team_classifier.classify_player(
                        frame, track.bbox
                    )
                
                entities.append({
                    'type': 'player',
                    'position': court_pos,
                    'team_id': self.team_assignments[track.track_id],
                    'track_id': track.track_id
                })
            elif track.class_id == 1:  # Ball
                entities.append({
                    'type': 'ball',
                    'position': court_pos,
                    'track_id': track.track_id
                })
            elif track.class_id == 2:  # Referee
                entities.append({
                    'type': 'referee',
                    'position': court_pos,
                    'track_id': track.track_id
                })
        
        # Render tactical map
        tactical_map = self.map_renderer.render(entities, self.trajectories)
        
        return annotated_frame, tactical_map
    
    def _annotate_frame(self, frame: np.ndarray, tracks: List[Track]) -> np.ndarray:
        """
        Draw bounding boxes and IDs on frame.
        
        Args:
            frame: Input frame.
            tracks: List of active tracks.
            
        Returns:
            Annotated frame.
        """
        annotated = frame.copy()
        
        for track in tracks:
            x1, y1, x2, y2 = track.bbox
            
            # Choose color based on class
            if track.class_id == 0:  # Player
                team_id = self.team_assignments.get(track.track_id, 0)
                color = self.map_renderer.team_colors.get(team_id, (128, 128, 128))
            elif track.class_id == 1:  # Ball
                color = self.map_renderer.ball_color
            else:  # Referee
                color = self.map_renderer.referee_color
            
            # Draw bounding box
            cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)
            
            # Draw label
            label = f"ID:{track.track_id}"
            if track.class_id == 0:
                team_id = self.team_assignments.get(track.track_id, 0)
                label = f"T{team_id}-{track.track_id}"
            
            label_size, _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
            cv2.rectangle(annotated, (x1, y1 - label_size[1] - 5), 
                         (x1 + label_size[0], y1), color, -1)
            cv2.putText(annotated, label, (x1, y1 - 5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        return annotated
    
    def process_video(self, input_path: str, output_path: str, 
                     show_preview: bool = False):
        """
        Process entire video.
        
        Args:
            input_path: Path to input video.
            output_path: Path to output video.
            show_preview: Whether to show preview window.
        """
        cap = cv2.VideoCapture(input_path)
        
        if not cap.isOpened():
            raise ValueError(f"Could not open video: {input_path}")
        
        # Get video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Create output video writer
        output_width = width + self.map_renderer.width
        output_height = max(height, self.map_renderer.height)
        
        # Use AVI format with XVID codec for better compatibility
        # Change extension to .avi for better codec support
        if output_path.endswith('.mp4'):
            output_path_avi = output_path.replace('.mp4', '.avi')
        else:
            output_path_avi = output_path
        
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        out = cv2.VideoWriter(output_path_avi, fourcc, fps, (output_width, output_height))
        
        if not out.isOpened():
            # Try H264 codec
            fourcc = cv2.VideoWriter_fourcc(*'H264')
            out = cv2.VideoWriter(output_path_avi, fourcc, fps, (output_width, output_height))
        
        if not out.isOpened():
            raise RuntimeError(f"Could not initialize video writer for: {output_path_avi}")
        
        frame_id = 0
        
        print(f"Processing video: {input_path}")
        print(f"Total frames: {total_frames}")
        print(f"Output: {output_path_avi}")
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Process frame
                annotated_frame, tactical_map = self.process_frame(frame, frame_id)
                
                # Combine frames side-by-side
                combined = np.zeros((output_height, output_width, 3), dtype=np.uint8)
                
                # Left: annotated video
                combined[:height, :width] = annotated_frame
                
                # Right: tactical map (centered vertically if needed)
                map_y_offset = (output_height - self.map_renderer.height) // 2
                combined[map_y_offset:map_y_offset + self.map_renderer.height, 
                        width:width + self.map_renderer.width] = tactical_map
                
                # Write frame
                out.write(combined)
                
                # Show preview
                if show_preview:
                    cv2.imshow('Volleyball Analytics', combined)
                    if cv2.waitKey(1) & 0xFF == ord('q'):
                        break
                
                frame_id += 1
                if frame_id % 30 == 0:
                    progress = (frame_id / total_frames) * 100
                    print(f"Progress: {frame_id}/{total_frames} ({progress:.1f}%)")
        
        finally:
            cap.release()
            # Properly release video writer
            if 'out' in locals() and out.isOpened():
                out.release()
            if show_preview:
                cv2.destroyAllWindows()
        
        print(f"Processing complete. Output saved to: {output_path_avi}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description='Volleyball Analytics System')
    parser.add_argument('--input', '-i', type=str, required=True,
                       help='Input video path')
    parser.add_argument('--output', '-o', type=str, default='output/result.mp4',
                       help='Output video path')
    parser.add_argument('--model', '-m', type=str, default=None,
                       help='Path to YOLOv8 model weights')
    parser.add_argument('--conf', type=float, default=0.25,
                       help='Detection confidence threshold')
    parser.add_argument('--preview', action='store_true',
                       help='Show preview window during processing')
    
    args = parser.parse_args()
    
    # Create output directory
    output_dir = os.path.dirname(args.output)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    else:
        # If no directory specified, create default output directory
        os.makedirs('output', exist_ok=True)
        args.output = os.path.join('output', args.output)
    
    # Initialize pipeline
    pipeline = VolleyballAnalyticsPipeline(
        model_path=args.model,
        conf_threshold=args.conf
    )
    
    # Process video
    pipeline.process_video(args.input, args.output, show_preview=args.preview)


if __name__ == '__main__':
    main()

