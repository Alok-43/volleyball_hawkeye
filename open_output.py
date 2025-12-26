"""
Open output folder and show output videos.
"""
import os
import subprocess
import platform
import glob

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
            print(f"[OK] Opened output folder in File Explorer")
        elif system == 'Darwin':  # macOS
            subprocess.run(['open', output_dir])
            print(f"[OK] Opened output folder in Finder")
        else:  # Linux
            subprocess.run(['xdg-open', output_dir])
            print(f"[OK] Opened output folder")
        
        print(f"\nFolder path: {output_dir}")
        
        # List files
        video_files = sorted(glob.glob(os.path.join(output_dir, '*.avi')))
        video_files.extend(sorted(glob.glob(os.path.join(output_dir, '*.mp4'))))
        
        if video_files:
            print(f"\nFound {len(video_files)} video file(s):")
            for f in video_files:
                size_mb = os.path.getsize(f) / (1024 * 1024)
                print(f"  - {os.path.basename(f)} ({size_mb:.2f} MB)")
        else:
            print("\nNo video files found in output folder.")
        
    except Exception as e:
        print(f"[ERROR] Could not open folder: {e}")
        print(f"\nManual path: {output_dir}")

if __name__ == '__main__':
    open_output_folder()

