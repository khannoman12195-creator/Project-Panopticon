
import pandas as pd
import numpy as np

# Reproducible random data
np.random.seed(42)

# Exam duration: 100 seconds
time = pd.date_range(
    start="2026-11-15 10:00:00",
    periods=100,
    freq="s"
)

# Video dataset
video_data = pd.DataFrame({
    "timestamp": time,
    "gaze_score": np.random.uniform(0, 1, 100),
    "head_pose": np.random.uniform(-30, 30, 100),
    "audio_level": np.random.uniform(0, 1, 100)
})

# Simulate dropped video frames
video_data.loc[20:24, "gaze_score"] = np.nan
video_data.loc[50:54, "audio_level"] = np.nan

# System telemetry events
telemetry_data = pd.DataFrame({
    "timestamp": [
        time[10],
        time[25],
        time[45],
        time[70],
        time[85]
    ],
    "event": [
        "tab_switch",
        "copy",
        "tab_switch",
        "paste",
        "tab_switch"
    ]
})

# Save CSV files
video_data.to_csv("data/video.csv", index=False)
telemetry_data.to_csv(
    "data/system_telemetry.csv",
    index=False
)

print("Datasets generated successfully!")
print("Video dataset:", video_data.shape)
print("Telemetry dataset:", telemetry_data.shape)
