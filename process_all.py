"""
Process all videos in videos/ directory.
"""
import os
import glob
import sys
from main import VolleyballAnalyticsPipeline

def process_all_videos():
    """Process all videos in videos directory."""
    video_dir = 'videos'
    output_dir = 'output'
    
    if not os.path.exists(video_dir):
        print(f"[ERROR] Videos directory not found: {video_dir}")
        return
    
    # Find all video files
    extensions = ['*.mp4', '*.avi', '*.mov', '*.mkv', '*.flv', '*.wmv', '*.m4v']
    video_files = []
    
    for ext in extensions:
        video_files.extend(glob.glob(os.path.join(video_dir, ext)))
        video_files.extend(glob.glob(os.path.join(video_dir, ext.upper())))
    
    if len(video_files) == 0:
        print(f"[ERROR] No video files found in {video_dir}/ directory")
        return
    
    video_files = sorted(video_files)
    print("=" * 60)
    print(f"PROCESSING ALL VIDEOS ({len(video_files)} videos)")
    print("=" * 60)
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Initialize pipeline once (reused for all videos)
    print("\n[INFO] Initializing pipeline...")
    pipeline = VolleyballAnalyticsPipeline(conf_threshold=0.25)
    
    # Process each video
    results = []
    for i, video_path in enumerate(video_files, 1):
        video_name = os.path.splitext(os.path.basename(video_path))[0]
        output_path = os.path.join(output_dir, f"{video_name}_result.mp4")
        
        print(f"\n[{i}/{len(video_files)}] Processing: {os.path.basename(video_path)}")
        print(f"  Output: {output_path}")
        
        try:
            pipeline.process_video(video_path, output_path, show_preview=False)
            
            # Check if output was created
            if os.path.exists(output_path):
                file_size = os.path.getsize(output_path) / (1024 * 1024)  # MB
                print(f"  [SUCCESS] Completed - {file_size:.2f} MB")
                results.append((video_name, True, file_size))
            else:
                print(f"  [WARNING] Output file not found")
                results.append((video_name, False, 0))
        
        except Exception as e:
            print(f"  [ERROR] Failed: {e}")
            results.append((video_name, False, 0))
    
    # Summary
    print("\n" + "=" * 60)
    print("PROCESSING SUMMARY")
    print("=" * 60)
    
    successful = sum(1 for _, success, _ in results if success)
    print(f"\nSuccessfully processed: {successful}/{len(results)} videos\n")
    
    for video_name, success, size in results:
        status = "[OK]" if success else "[FAIL]"
        size_str = f"{size:.2f} MB" if success else "N/A"
        print(f"  {status} {video_name}: {size_str}")
    
    print("\n" + "=" * 60)
    print(f"All outputs saved to: {os.path.abspath(output_dir)}")
    print("=" * 60)

if __name__ == '__main__':
    process_all_videos()

