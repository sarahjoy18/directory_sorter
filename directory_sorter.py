import os
import shutil
from datetime import datetime

SRC = input("Source folder: ").strip()
DST = input("Destination folder: ").strip()
FILE_TYPE = input("File Type to clean: ").strip()
os.makedirs(DST, exist_ok=True)
file_counter = 0

for name in os.listdir(SRC):
    if name.lower().startswith("") and name.lower().endswith("."+FILE_TYPE):
        src_path = os.path.join(SRC, name)
        stamp    = datetime.fromtimestamp(os.path.getmtime(src_path)).strftime("%Y-%m-%d_%H%M%S")
        new_folder_name = f"{DST}\\{FILE_TYPE}\\"+ datetime.fromtimestamp(os.path.getmtime(src_path)).strftime("%Y-%m")
        os.makedirs(new_folder_name, exist_ok=True)
        dst_path = os.path.join(f"{new_folder_name}",f"{name}")
        shutil.move(src_path, dst_path)
        file_counter += 1
        print("Moved:", name)

print("===================================\nTotal files cleaned:", file_counter)