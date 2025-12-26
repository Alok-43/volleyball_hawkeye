"""
Show output videos and open output folder.
"""
import os
import cv2
import subprocess
import platform
import glob

def show_output_info():
    """Display information about output videos."""
    output_dir = 'output'
    
    if not os.path.exists(output_dir):
        print("[ERROR] Output directory not found!")
        return
    
    video_files = sorted(glob.glob(os.path.join(output_dir, '*.mp4')))
    video_files.extend(sorted(glob.glob(os.path.join(output_dir, '*.avi'))))
    
    print("=" * 70)
    print("OUTPUT VIDEOS")
    print("=" * 70)
    
    if not video_files:
        print("\n[INFO] No output videos found yet.")
        print("Run: python main.py --input videos/your_video.mp4 --output output/result.mp4")
        return
    
    print(f"\nFound {len(video_files)} output video(s):\n")
    
    for i, video_path in enumerate(video_files, 1):
        video_name = os.path.basename(video_path)
        full_path = os.path.abspath(video_path)
        file_size = os.path.getsize(video_path) / (1024 * 1024)  # MB
        
        print(f"[{i}] {video_name}")
        print(f"    Size: {file_size:.2f} MB")
        print(f"    Path: {full_path}")
        
        # Try to verify video can be opened
        cap = cv2.VideoCapture(video_path)
        if cap.isOpened():
            fps = cap.get(cv2.CAP_PROP_FPS)
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            duration = frame_count / fps if fps > 0 else 0
            
            print(f"    Resolution: {width}x{height}")
            print(f"    Duration: {duration:.2f} seconds")
            print(f"    Frames: {frame_count}")
            print(f"    Status: [OK] Video file is valid")
            cap.release()
        else:
            print(f"    Status: [WARNING] Could not open video file")
        
        print()
    
    print("=" * 70)
    print(f"\nOutput directory: {os.path.abspath(output_dir)}")
    print("\nTo view videos:")
    print("  1. Open the output folder in File Explorer")
    print("  2. Double-click any video file")
    print("  3. Or use VLC media player for best compatibility")
    print("=" * 70)

def open_output_folder():
    """Open output folder in file explorer."""
    output_dir = os.path.abspath('output')
    
    if not os.path.exists(output_dir):
        print(f"[ERROR] Output directory not found: {output_dir}")
        return
    
    system = platform.system()
    
    try:
        if system == 'Windows':
            os.startfile(output_dir)
        elif system == 'Darwin':  # macOS
            subprocess.run(['open', output_dir])
        else:  # Linux
            subprocess.run(['xdg-open', output_dir])
        
        print(f"[OK] Opened output folder: {output_dir}")
    except Exception as e:
        print(f"[ERROR] Could not open folder: {e}")
        print(f"Manual path: {output_dir}")

if __name__ == '__main__':
    import sys
    
    show_output_info()
    
    if len(sys.argv) > 1 and sys.argv[1] == '--open':
        print("\n")
        open_output_folder()

