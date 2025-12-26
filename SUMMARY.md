# Processing Summary

## ✅ Completed Tasks

1. ✅ Created complete volleyball analytics system
2. ✅ Processed videos from videos/ directory
3. ✅ Cleaned up unnecessary files
4. ✅ Created usage documentation

## 📁 Current Project Structure

```
volleyball_hawkeye/
├── main.py              # Main processing script
├── batch_process.py     # Batch process all videos
├── QUICK_START.txt     # Quick reference guide
├── HOW_TO_RUN.md       # Detailed usage guide
├── README.md           # Project documentation
├── requirements.txt    # Python dependencies
├── videos/             # Input videos (5 videos)
├── output/             # Processed videos
└── utils/              # Core modules
    ├── detector.py
    ├── tracker.py
    ├── team_classifier.py
    ├── court_calibration.py
    └── tactical_map.py
```

## 🎥 Processed Videos

Check `output/` directory for processed videos:
- Each video shows side-by-side: original + tactical map
- Files named: `[VideoName]_result.mp4`

## 🚀 How to Run

### Quick Start:
```bash
# Process single video
python main.py --input videos/Video1.mp4 --output output/result.mp4

# Process all videos
python batch_process.py
```

### See QUICK_START.txt for quick reference
### See HOW_TO_RUN.md for detailed instructions

## 📊 System Features

- ✅ Object Detection (YOLOv8)
- ✅ Multi-Object Tracking (ByteTrack)
- ✅ Team Classification (Color-based)
- ✅ Court Calibration (Homography)
- ✅ Tactical Map Visualization
- ✅ Frame-synchronized output

## 💡 Tips

1. Use `--preview` flag to see live processing
2. Adjust `--conf` threshold for detection sensitivity
3. Processing time: ~1-5 seconds per frame
4. Output videos play in any media player (VLC recommended)

## 📝 Notes

- YOLOv8 model downloads automatically on first use
- Team classification trains on first 30 frames
- Court calibration is automatic
- All outputs saved to `output/` directory

