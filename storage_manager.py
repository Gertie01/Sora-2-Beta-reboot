import os
import glob
from datetime import datetime

OUTPUT_DIR = "outputs"

def init_storage():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

def save_video(temp_path):
    init_storage()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"video_{timestamp}.mp4"
    dest_path = os.path.join(OUTPUT_DIR, filename)
    import shutil
    shutil.copy(temp_path, dest_path)
    return dest_path

def get_all_videos():
    init_storage()
    return sorted(glob.glob(os.path.join(OUTPUT_DIR, "*.mp4")), key=os.path.getmtime, reverse=True)