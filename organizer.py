import argparse
from pathlib import Path
import shutil

from config import FILE_CATEGORIES
from utils import create_folder

parser = argparse.ArgumentParser(
    description="Smart File Organizer"
)

parser.add_argument(
    "folder",
    help="Path to the folder to organize"
)

args = parser.parse_args()

path = Path(args.folder)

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

            print(f"✓ Moved {file.name} -> {category}")

            moved = True

            break

    if not moved:

        destination = path / "Others"

        create_folder(destination)

        shutil.move(str(file), destination / file.name)

        print(f"✓ Moved {file.name} -> Others")