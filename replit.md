# Parkinson's Detection System - Replit Project

## Overview

Clean, lightweight Parkinson's Disease detection system rebuilt from scratch with minimal dependencies. This version focuses on simplicity and offline capability.

## Recent Changes (November 19, 2025)

### Complete Rebuild
- Removed all ML models, datasets, and complex dependencies
- Created clean modular structure with separate files for each feature
- Simplified codebase to be beginner-friendly
- Reduced dependencies to essential packages only

### Current Structure
```
main.py                    # Streamlit app entry point
facial_live.py            # OpenCV camera capture
audio_record.py           # Sounddevice audio recording
motion_report.py          # User input motion assessment
report_generator.py       # ReportLab PDF generation
requirements.txt          # Minimal dependencies
```

### Features
1. Live facial image capture (OpenCV)
2. Live audio recording (sounddevice - **note: requires local PortAudio**)
3. Manual motion assessment entry
4. PDF report generation with all collected data

## Project Architecture

**Type**: Streamlit web application
**Runtime**: Python 3.11
**Dependencies**: streamlit, opencv-python, sounddevice, soundfile, reportlab, numpy

### Key Decisions
- **Removed ML Models**: Eliminated sklearn, librosa, mediapipe to keep project lightweight
- **Manual Input**: Motion detection now based on user-entered report details instead of complex analysis
- **Offline First**: Designed to run on local machines without cloud dependencies
- **Simple Structure**: Each module is a single file with clear purpose

## Known Limitations

### Cloud Environment (Replit)
- **Audio recording doesn't work** in Replit due to missing PortAudio system library
- Camera access may be limited in cloud environments
- For full functionality, download and run locally

### Local Environment
- Requires PortAudio installation for audio recording
- Requires webcam for facial recording
- Requires microphone for audio recording

## User Preferences

- **Code Style**: Clean, minimal, beginner-friendly
- **Structure**: Modular with separate files per feature
- **Dependencies**: Keep to absolute minimum
- **Focus**: Offline capability and local VS Code compatibility

## Development Notes

### Data Storage
- `data/facial/` - Captured facial images
- `data/audio/` - Recorded audio files
- `data/reports/` - Generated PDF reports

### Workflow
- Single workflow: "Parkinson's Detection System"
- Command: `streamlit run main.py --server.port 5000`
- Port 5000 for webview compatibility

## Future Enhancements

If requested:
- Add simple ML models (optional, lightweight only)
- Add sample data for testing
- Improve PDF report design
- Add more motion assessment parameters
