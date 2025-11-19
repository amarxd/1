# Parkinson's Detection System

Simple offline detection system with live recording capabilities for Parkinson's Disease screening.

## Project Structure

```
├── main.py                 # Main Streamlit application (entry point)
├── facial_live.py          # Live facial video recording using OpenCV
├── audio_record.py         # Live audio recording using sounddevice
├── motion_report.py        # Motion detection based on user input
├── report_generator.py     # PDF report generator using reportlab
└── requirements.txt        # Python dependencies
```

## Features

1. **Facial Recording** - Capture live snapshots from webcam
2. **Audio Recording** - Record audio from microphone
3. **Motion Report** - Enter motion assessment details manually
4. **PDF Report Generator** - Create downloadable medical reports

## Installation for Local Use (VS Code)

### Prerequisites
- Python 3.11 or higher
- Webcam
- Microphone
- PortAudio library

### Windows

```bash
# Install Python dependencies
pip install -r requirements.txt

# Note: sounddevice should work out of the box on Windows
```

### Linux

```bash
# Install PortAudio
sudo apt-get install portaudio19-dev

# Install Python dependencies
pip install -r requirements.txt
```

### macOS

```bash
# Install PortAudio
brew install portaudio

# Install Python dependencies
pip install -r requirements.txt
```

## Running the Application

```bash
streamlit run main.py
```

The application will open in your default web browser at `http://localhost:8501`

## How to Use

1. **Home Page** - Overview of all modules
2. **Facial Recording** - Click "Capture Image from Camera" to take a snapshot
3. **Audio Recording** - Select duration and click "Start Recording" to record audio
4. **Motion Report** - Fill in the motion assessment form with patient symptoms
5. **Generate PDF Report** - Enter patient details and download the complete report

## PDF Report Contents

The generated PDF includes:
- Patient details (name, age, gender, clinician)
- Facial image snapshot (if captured)
- Audio recording filename (if recorded)
- Motion assessment details
- Timestamp
- Medical disclaimer

## Notes

- **Cloud Environment**: Audio recording may not work in cloud environments (like Replit) due to PortAudio library requirements. Download and run locally for full functionality.
- **Camera Access**: The browser will request camera permissions when capturing facial images.
- **Microphone Access**: The browser will request microphone permissions when recording audio.
- **Data Storage**: All captured data is stored in the `data/` directory.
- **Offline Capable**: This system works completely offline once dependencies are installed.

## Data Privacy

All data (images, audio, reports) is stored locally on your machine. No data is sent to external servers.

## Medical Disclaimer

This system is for screening purposes only and should NOT be used as a substitute for professional medical diagnosis. Always consult with qualified healthcare providers for proper medical evaluation.

## License

Free to use for educational and non-commercial purposes.
