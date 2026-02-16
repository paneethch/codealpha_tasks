import os
import shutil

source_folder = "sourceimg"
destination_folder = "jpg_images"

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

for file in os.listdir(source_folder):
    if file.endswith(".jpg"):
        shutil.move(os.path.join(source_folder, file),os.path.join(destination_folder, file))
        print(f"Moved: {file}")

print("All .jpg files moved successfully!")