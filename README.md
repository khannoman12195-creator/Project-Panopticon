# Project Panopticon

Panopticon is a small data-science project for detecting suspicious online exam behavior using webcam and system telemetry signals such as gaze, head pose, audio level, and browser activity events.

## Project goal

The goal is to identify abnormal behavior patterns during a test session, such as:
- repeated tab switching
- copy/paste activity
- unusual gaze direction
- audio and head-motion changes

## Dataset

The project uses synthetic data generated in `generate_data.py` and saved under `data/`:
- `data/video.csv` — video-based behavioral signals
- `data/system_telemetry.csv` — browser/system events

## Workflow

The notebook `notebooks/Project_Panopticon.ipynb` performs the following:
1. Loads the datasets
2. Cleans missing values using interpolation
3. Converts timestamps to datetime objects
4. Merges video and telemetry data
5. Creates rolling averages for each signal
6. Builds a Random Forest classifier to detect suspicious activity
7. Evaluates model metrics such as accuracy, precision, recall, and confusion matrix

## Files in this repository
- `generate_data.py` — creates the synthetic datasets
- `notebooks/Project_Panopticon.ipynb` — complete analysis and model workflow
- `panopticon_model.pkl` — trained model artifact
- `data/` — generated CSV files

## How to run

1. Install required dependencies:
   ```bash
   pip install pandas numpy matplotlib scikit-learn jupyter
   ```
2. Generate the data:
   ```bash
   python generate_data.py
   ```
3. Open the notebook:
   ```bash
   jupyter notebook notebooks/Project_Panopticon.ipynb
   ```

## Notes

This project is a demonstration/prototype built on synthetic samples. It is useful for showcasing a behavior-monitoring pipeline, but for a production deployment you would replace the synthetic data with real system telemetry and video analytics sources.

## Share-ready summary

Panopticon is a machine-learning prototype that detects suspicious behavior during online assessments by combining gaze, head pose, audio signals, and system interaction events into one risk model.
