from pathlib import Path
import shutil

from config import FILE_CATEGORIES
from utils import create_folder

folder = input("Enter folder path: ").strip('"')

path = Path(folder)

if not path.exists():
    print("Folder does not exist!")
    exit()

for file in path.iterdir():

    if not file.is_file():
        continue

    moved = False

    for category, extensions in FILE_CATEGORIES.items():

        if file.suffix.lower() in extensions:

            destination = path / category

            create_folder(destination)

            shutil.move(str(file), destination / file.name)

            print(f"Moved {file.name} -> {category}")

            moved = True

            break

    if not moved:

        destination = path / "Others"

        create_folder(destination)

        shutil.move(str(file), destination / file.name)

        print(f"Moved {file.name} -> Others")