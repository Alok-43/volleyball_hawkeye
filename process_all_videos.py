"""
Process all videos with error handling and verification.
"""
import os
import glob
import cv2
from main import VolleyballAnalyticsPipeline

def verify_video(video_path):
    """Verify video file is valid and playable."""
    try:
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            return False, "Could not open video"
        
        ret, frame = cap.read()
        cap.release()
        
        if not ret:
            return False, "Could not read frames"
        
        return True, "OK"
    except Exception as e:
        return False, str(e)

def process_all():
    """Process all videos with error handling."""
    video_dir = 'videos'
    output_dir = 'output'
    
    # Find all videos
    videos = sorted(glob.glob(os.path.join(video_dir, '*.mp4')))
    videos.extend(sorted(glob.glob(os.path.join(video_dir, '*.MP4'))))
    
    if not videos:
        print("[ERROR] No videos found in videos/ directory")
        return
    
    print("=" * 70)
    print("PROCESSING ALL VIDEOS")
    print("=" * 70)
    print(f"Found {len(videos)} video(s) to process\n")
    
    os.makedirs(output_dir, exist_ok=True)
    
    # Initialize pipeline once
    print("[INFO] Initializing pipeline...")
    try:
        pipeline = VolleyballAnalyticsPipeline(conf_threshold=0.25)
        print("[OK] Pipeline initialized\n")
    except Exception as e:
        print(f"[ERROR] Failed to initialize pipeline: {e}")
        return
    
    results = []
    
    for i, video_path in enumerate(videos, 1):
        video_name = os.path.splitext(os.path.basename(video_path))[0]
        output_path = os.path.join(output_dir, f"{video_name}_result.avi")
        
        print(f"[{i}/{len(videos)}] Processing: {video_name}")
        print(f"  Input:  {video_path}")
        print(f"  Output: {output_path}")
        
        # Check if already exists and is valid
        if os.path.exists(output_path):
            is_valid, msg = verify_video(output_path)
            if is_valid:
                size = os.path.getsize(output_path) / (1024 * 1024)
                print(f"  [SKIP] Already exists and is valid ({size:.2f} MB)\n")
                results.append((video_name, True, size, "Already processed"))
                continue
            else:
                print(f"  [WARN] Existing file invalid, reprocessing...")
                try:
                    os.remove(output_path)
                except:
                    pass
        
        # Process video
        try:
            pipeline.process_video(video_path, output_path, show_preview=False)
            
            # Verify output
            if os.path.exists(output_path):
                is_valid, msg = verify_video(output_path)
                size = os.path.getsize(output_path) / (1024 * 1024)
                
                if is_valid:
                    print(f"  [SUCCESS] Completed - {size:.2f} MB - Valid video\n")
                    results.append((video_name, True, size, "Success"))
                else:
                    print(f"  [WARNING] File created but invalid: {msg}\n")
                    results.append((video_name, False, size, f"Invalid: {msg}"))
            else:
                print(f"  [ERROR] Output file not created\n")
                results.append((video_name, False, 0, "File not created"))
        
        except Exception as e:
            print(f"  [ERROR] Processing failed: {e}\n")
            import traceback
            traceback.print_exc()
            results.append((video_name, False, 0, str(e)))
    
    # Summary
    print("=" * 70)
    print("PROCESSING SUMMARY")
    print("=" * 70)
    
    successful = [r for r in results if r[1]]
    failed = [r for r in results if not r[1]]
    
    print(f"\nSuccessfully processed: {len(successful)}/{len(results)} videos\n")
    
    if successful:
        print("SUCCESSFUL:")
        for video_name, _, size, msg in successful:
            print(f"  [OK] {video_name}: {size:.2f} MB - {msg}")
    
    if failed:
        print("\nFAILED:")
        for video_name, _, size, msg in failed:
            print(f"  [FAIL] {video_name}: {msg}")
    
    print("\n" + "=" * 70)
    print(f"All outputs saved to: {os.path.abspath(output_dir)}")
    print("=" * 70)
    
    return len(successful) == len(results)

if __name__ == '__main__':
    success = process_all()
    exit(0 if success else 1)

