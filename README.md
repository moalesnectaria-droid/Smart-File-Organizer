#  Smart File Organizer

A lightweight Python application that automatically organizes files into categorized folders based on their file extensions.

---

## Features

-  Automatically organizes files by category
-  Supports Images
-  Supports Documents
-  Supports Music
-  Supports Videos
-  Supports Archives
-  Supports Source Code
-  Creates folders automatically
-  Simple Command Line Interface (CLI)

---

##  Technologies

- Python 3
- pathlib
- shutil
- argparse

---

##  Project Structure

```
Smart-File-Organizer/
│
├── organizer.py
├── config.py
├── utils.py
├── report.py
├── requirements.txt
│
├── logs/
├── reports/
└── tests/
```

---

##  Installation

Clone the repository

```bash
git clone https://github.com/moalesnectaria-droid/Smart-File-Organizer.git
```

Go into the project

```bash
cd Smart-File-Organizer
```

---

## Usage

Run:

```bash
python organizer.py "C:\Users\Username\Downloads"
```

Example:

Before

```
Downloads/

cat.jpg
resume.pdf
song.mp3
movie.mp4
script.py
```

After

```
Downloads/

Images/
    cat.jpg

Documents/
    resume.pdf

Music/
    song.mp3

Videos/
    movie.mp4

Code/
    script.py
```

---

##  Categories

| Folder | Extensions |
|---------|------------|
| Images | .jpg .jpeg .png .gif .bmp |
| Documents | .pdf .doc .docx .txt |
| Videos | .mp4 .avi .mov |
| Music | .mp3 .wav |
| Archives | .zip .rar .7z |
| Code | .py .java .cpp .js .html .css |

---

##  Future Improvements

- Duplicate file detection
- Logging
- Report generation
- Drag & Drop support
- Graphical User Interface (GUI)

---

##  Author

**Maria-Nectaria Nistor-Terente**

Computer Science Student at the University of Westminster

Interested in:

- Software Engineering
- Artificial Intelligence
- Machine Learning
- Frontend Development

---

⭐ If you like this project, consider giving it a star!
