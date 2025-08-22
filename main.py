from src.attendance import start_attendance
from src.utils import ensure_dirs

if __name__ == "__main__":
    ensure_dirs()
    print("🎯 Starting Smart Attendance System...")
    start_attendance()
