"""
Batch process all videos - simple and reliable.
"""
import os
import glob
from main import VolleyballAnalyticsPipeline

def main():
    video_dir = 'videos'
    output_dir = 'output'
    
    # Find videos
    videos = sorted(glob.glob(os.path.join(video_dir, '*.mp4')))
    videos.extend(sorted(glob.glob(os.path.join(video_dir, '*.MP4'))))
    
    if not videos:
        print("No videos found in videos/ directory")
        return
    
    print(f"Found {len(videos)} video(s) to process\n")
    
    os.makedirs(output_dir, exist_ok=True)
    pipeline = VolleyballAnalyticsPipeline(conf_threshold=0.25)
    
    for i, video_path in enumerate(videos, 1):
        video_name = os.path.splitext(os.path.basename(video_path))[0]
        output_path = os.path.join(output_dir, f"{video_name}_result.avi")
        
        # Skip if already processed
        if os.path.exists(output_path):
            size = os.path.getsize(output_path) / (1024 * 1024)
            print(f"[{i}/{len(videos)}] SKIP: {video_name} (already exists, {size:.1f} MB)")
            continue
        
        print(f"[{i}/{len(videos)}] Processing: {video_name}")
        try:
            pipeline.process_video(video_path, output_path, show_preview=False)
            size = os.path.getsize(output_path) / (1024 * 1024)
            print(f"         SUCCESS: {size:.1f} MB\n")
        except Exception as e:
            print(f"         ERROR: {e}\n")
    
    print("=" * 60)
    print("BATCH PROCESSING COMPLETE")
    print("=" * 60)
    print(f"\nAll outputs saved to: {os.path.abspath(output_dir)}")

if __name__ == '__main__':
    main()

