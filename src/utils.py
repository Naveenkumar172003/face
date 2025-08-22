import os
from datetime import datetime
import pandas as pd

ATTENDANCE_FILE = "attendance/attendance.csv"

def ensure_dirs(dirs=None):
    """
    Ensures that the provided directories exist.
    If dirs is None, creates default directories.
    """
    if dirs is None:
        dirs = ["dataset", "models", "encodings", "attendance/logs"]
    for directory in dirs:
        os.makedirs(directory, exist_ok=True)

def mark_attendance(name):
    """
    Marks attendance for a given person.
    Avoids duplicate entries for the same day.
    """
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    # Load existing attendance or create new DataFrame
    if os.path.exists(ATTENDANCE_FILE):
        df = pd.read_csv(ATTENDANCE_FILE)
    else:
        df = pd.DataFrame(columns=["Name", "Date", "Time"])

    # Avoid duplicate entries for the same person on the same day
    if not ((df["Name"] == name) & (df["Date"] == date)).any():
        df.loc[len(df)] = [name, date, time]
        df.to_csv(ATTENDANCE_FILE, index=False)
        print(f"[INFO] Marked {name} present at {time}")
    else:
        print(f"[INFO] {name} is already marked present today.")
