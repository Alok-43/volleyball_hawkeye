# Where Are My Output Videos?

## Output Location

All processed videos are saved in:
```
C:\volleyball_hawkeye\output\
```

## Quick Ways to Find Outputs

### Method 1: Open Output Folder (Easiest)
```bash
python open_output.py
```
This will automatically open the output folder in Windows File Explorer.

### Method 2: Check Output Info
```bash
python show_output.py
```
This shows all output videos with details.

### Method 3: Manual Navigation
1. Open File Explorer
2. Navigate to: `C:\volleyball_hawkeye\output\`
3. You'll see all processed videos there

## Current Output Files

Based on processing, you should see:
- `Video1_result.avi` (or .mp4)
- `Video2_result.avi` (or .mp4)
- `Video3_result.avi` (or .mp4)
- `Video4_result.avi` (or .mp4)
- `Video5_result.avi` (or .mp4)

## Video Format

**Note**: Videos are now saved as `.avi` format for better compatibility. They can be played in:
- Windows Media Player
- VLC Media Player (recommended)
- Any standard video player

## What Each Video Shows

- **Left Side**: Original video with bounding boxes, track IDs, and team labels
- **Right Side**: Top-down tactical map showing player positions and ball trajectory

## If Videos Don't Play

1. **Try VLC Media Player** (most compatible): https://www.videolan.org/
2. **Check file size** - should be > 0 MB
3. **Re-process** if needed: `python main.py --input videos/Video1.mp4 --output output/Video1_result.avi`

## Quick Commands

```bash
# Show output info
python show_output.py

# Open output folder
python open_output.py

# Process a video
python main.py --input videos/your_video.mp4 --output output/result.avi
```

