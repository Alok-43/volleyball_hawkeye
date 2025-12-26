# Volleyball Hawk-Eye Analytics System

Production-grade computer vision pipeline for volleyball match analysis.

## Features

- **Object Detection**: YOLOv8-based detection of players, ball, and referee
- **Multi-Object Tracking**: ByteTrack algorithm for stable ID tracking
- **Team Classification**: Automatic team assignment via jersey color clustering
- **Court Calibration**: Homography-based projection to top-down view
- **Tactical Map**: Real-time Hawk-Eye-style visualization
- **Synchronized Visualization**: Side-by-side video and tactical map

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py --input path/to/video.mp4 --output output/result.mp4
```

### Options

- `--input, -i`: Input video path (required)
- `--output, -o`: Output video path (default: `output/result.mp4`)
- `--model, -m`: Path to custom YOLOv8 model weights (optional)
- `--conf`: Detection confidence threshold (default: 0.25)
- `--preview`: Show preview window during processing

## Project Structure

```
volleyball_hawkeye/
├── main.py                 # Main pipeline
├── run_test.py            # Automated test script
├── test_setup.py          # Setup verification
├── test_video.py          # Video file verification
├── utils/
│   ├── detector.py        # YOLOv8 detection
│   ├── tracker.py         # ByteTrack tracking
│   ├── team_classifier.py # Team classification
│   ├── court_calibration.py # Homography calibration
│   └── tactical_map.py    # Map rendering
├── videos/                # Input videos (upload here)
├── models/                # Model weights (optional)
├── output/                # Output videos
└── requirements.txt
```

## Quick Test

1. Upload your volleyball video to the `videos/` directory
2. Run: `python run_test.py`
3. Check the output in `output/` directory

## Verification

To verify the installation is working correctly:

```bash
python test_setup.py
```

This will check:
- All required packages are installed
- All custom modules can be imported
- Pipeline can be initialized
- OpenCV is working
- YOLOv8 is available

Expected output: All tests should show `[OK]` and `PASS` status.

## Notes

- The system uses a pretrained YOLOv8 model by default. For best results, fine-tune on volleyball-specific data.
- Court calibration uses automatic detection but can be manually adjusted.
- Team classification trains automatically on the first 30 frames.
- The YOLOv8 model will be downloaded automatically on first use (~6MB).

