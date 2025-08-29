import csv
import os
from datetime import datetime

LOG_FILE = os.path.join(os.path.dirname(__file__), "detections.csv")

def init_logger():
    """Create log file with header if not exists."""
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "frame_no", "faces_detected"])

def log_detection(frame_no, faces_count):
    """Log detection result into CSV file."""
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), frame_no, faces_count])
