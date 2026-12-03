# Apex Fastpitch Biomechanics Agent

A softball pitching and hitting biomechanics analyzer built with Streamlit.

## Features

- Upload softball pitching videos
- Upload softball hitting videos
- Video playback inside the application
- Biomechanics dashboard
- Foundation for AI-powered movement analysis

## Current Status

This is an early demonstration version.

### Current Functionality

- Streamlit cloud deployment
- Video upload
- In-app video playback
- Analyze button workflow
- Custom Python module loading
- Foundation for pose detection pipeline

### Development Progress

#### Completed

- Streamlit application deployed
- Video upload working
- Video playback working
- Analyze button working
- Custom module imports working
- Project structure established

#### In Progress

- OpenCV cloud compatibility
- MediaPipe cloud compatibility
- Pose detection pipeline

#### Planned

- Pose estimation
- Joint angle analysis
- Pitching mechanics scoring
- Hitting mechanics scoring
- Kinematic sequencing analysis
- AI coaching recommendations
- Downloadable reports

### Known Issues

- OpenCV import currently fails in Streamlit Cloud
- MediaPipe depends on OpenCV and cannot be tested until OpenCV is resolved

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

## Project Structure

```text
biomechanics-agent/
│
├── app.py
├── pose_detector.py
├── pitching.py
├── hitting.py
├── metrics.py
├── reports.py
├── requirements.txt
├── runtime.txt
│
├── analysis/
│
└── training_v1/
```

## Technologies

- Python
- Streamlit
- MediaPipe
- OpenCV
- NumPy
- Pandas
- Plotly
- Matplotlib

## Roadmap

### Phase 1 ✅

- Stable cloud deployment
- Video upload
- Video playback

### Phase 2 🚧

- OpenCV compatibility
- MediaPipe compatibility
- Pose landmark detection

### Phase 3

- Elbow angle measurement
- Knee angle measurement
- Shoulder tilt analysis
- Hip rotation analysis

### Phase 4

- Pitching scorecard
- Hitting scorecard
- Movement quality scoring

### Phase 5

- AI-generated coaching feedback
- Personalized improvement recommendations
- PDF report generation

## Author

Jason Number 1 Dad Maker
