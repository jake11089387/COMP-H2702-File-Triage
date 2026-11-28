# File Triage and SHA-256 Hash Analysis

# Project Overview

This project is a Python program that checks files and looks at their information. It uses SHA-256 hashes to see if files match from a list of known hashes.

It can find unknown files and also files that have the same contents.

# Features

- Checks files in a folder.
- Finds file names, types and sizes.
- Records when files were last changed.
- Creates SHA-256 hashes.
- Checks hashes against a CSV file.
- Marks files as known or unknown.
- Finds duplicate files.
- Sorts files by size.
- Creates a text report with the results.

# Requirements

- Python 3
- Standard Python libraries: os, csv, hashlib and datetime.

No extra packages are needed.

# Project Files

- `file_triage.py` - main Python program.
- `hashes_reference.csv` - known hashes.
- `sample_a.txt` to `sample_e.bin` - five sample files.
- `triage_report.txt` - report created by the program.

# How to Run

1. Download the project files.
2. Open the folder in VS Code.
3. Open the terminal.
4. Run this command:

 bash
python3 file_triage.py
 

5. Press Enter to use the current folder.

The program will check the files and create a report called `triage_report.txt`.

# Security Relevance

SHA-256 hashing helps check if files are the same or have been changed.

The program compares each file against the supplied list of known hashes. If a hash is not found, the file is marked as unknown.

This does NOT mean the file is dangerous. It just means it is not in the reference list.

# Limitations

- The program only checks against the supplied hashes.
- Changing a file will change its hash.
- It cannot tell if an unknown file is dangerous.
- It does not open or run the sample files.
