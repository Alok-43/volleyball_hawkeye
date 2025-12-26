# How to Run Volleyball Analytics System

## Quick Start

### 1. Process a Single Video

```bash
python main.py --input videos/your_video.mp4 --output output/result.mp4
```

### 2. Process All Videos in videos/ Directory

```bash
python process_all.py
```

This will automatically:
- Find all videos in `videos/` folder
- Process each one
- Save results to `output/` folder with `_result.mp4` suffix

### 3. Process with Preview (See Live Results)

```bash
python main.py --input videos/your_video.mp4 --output output/result.mp4 --preview
```

Press `q` in the preview window to stop processing.

## Command Line Options

```bash
python main.py [OPTIONS]

Required:
  --input, -i    Input video path

Optional:
  --output, -o   Output video path (default: output/result.mp4)
  --model, -m   Custom YOLOv8 model path (optional)
  --conf         Detection confidence threshold (default: 0.25)
  --preview      Show preview window during processing
```

## Examples

### Basic Usage
```bash
python main.py --input videos/match1.mp4
```

### Custom Output Location
```bash
python main.py --input videos/match1.mp4 --output my_results/analysis.mp4
```

### Adjust Detection Sensitivity
```bash
# Lower threshold = more detections (may include false positives)
python main.py --input videos/match1.mp4 --conf 0.15

# Higher threshold = fewer but more confident detections
python main.py --input videos/match1.mp4 --conf 0.4
```

### Process Multiple Videos
```bash
# Option 1: Use process_all.py
python process_all.py

# Option 2: Process individually
python main.py --input videos/Video1.mp4 --output output/Video1_result.mp4
python main.py --input videos/Video2.mp4 --output output/Video2_result.mp4
python main.py --input videos/Video3.mp4 --output output/Video3_result.mp4
```

## Output Format

Each processed video contains:
- **Left Side**: Original video with:
  - Bounding boxes around players, ball, and referee
  - Track IDs (persistent across frames)
  - Team labels (T0, T1) for players
  
- **Right Side**: Top-down tactical map showing:
  - Volleyball court outline
  - Net/center line
  - Player positions (colored by team)
  - Ball trajectory
  - Referee position

## System Requirements

- Python 3.8+
- All dependencies from `requirements.txt`
- GPU recommended (but not required) for faster processing

## Troubleshooting

### Video Won't Open
- Check file path is correct
- Verify video format is supported (mp4, avi, mov, mkv)
- Try: `python test_video.py videos/your_video.mp4`

### Processing is Slow
- Normal for high-resolution videos
- Progress updates every 30 frames
- Consider reducing video resolution for faster processing

### No Detections
- Lower confidence threshold: `--conf 0.15`
- Ensure video has clear view of players and court
- Check that YOLOv8 model downloaded correctly

### Output Video Won't Play
- Try VLC media player (most compatible)
- Check file size - should be > 0 MB
- Verify processing completed (check for "Processing complete" message)

## File Structure

```
volleyball_hawkeye/
├── main.py              # Main processing script
├── process_all.py       # Batch processing script
├── videos/              # Put input videos here
├── output/              # Processed videos saved here
├── utils/               # Core modules
└── requirements.txt     # Dependencies
```

## Tips

1. **First Run**: The YOLOv8 model (~6MB) downloads automatically on first use
2. **Team Classification**: Trains automatically on first 30 frames
3. **Court Calibration**: Auto-detects court boundaries
4. **Batch Processing**: Use `process_all.py` for multiple videos
5. **Preview Mode**: Use `--preview` to see results in real-time

## Performance

- Processing speed: ~1-5 seconds per frame (depends on hardware)
- For a 10-second video at 60fps: ~10-50 minutes
- Progress updates every 30 frames

## Next Steps

After processing, you can:
- Analyze player movements and trajectories
- Generate heatmaps (extend tactical_map.py)
- Calculate player speeds and distances
- Export tracking data to CSV/JSON

