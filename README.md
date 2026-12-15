# Download Folder Organizer - CLI Tool

A modular Python command-line tool that automatically
organizes files into folders based on their extensions.

Developed as part of CrunchyCode Internship Task 2.

## Features

- Automatic file categorization
- Safe dry-run mode
- Duplicate filename handling
- Custom INI configuration
- Command-line interface using argparse
- Professional logging with multiple levels
- Custom exception handling
- Hidden file and symbolic link protection

## Technologies Used

- Python
- argparse
- pathlib
- logging
- configparser
- Git and GitHub

## Project Structure

```text
main.py          - Command-line interface
organizer.py     - File organization logic
config.py        - Configuration management
exceptions.py    - Custom exception classes
config.ini       - File category settings
USAGE.md         - Detailed usage examples
requirements.txt - Dependency information
```

## Installation

Download or clone this repository and open a terminal
inside the project directory.

Python 3.12 is recommended.
No external Python libraries are required.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

Display available commands:

```bash
python3 main.py --help
```

Preview file organization:

```bash
python3 main.py ~/Downloads --dry-run
```

Organize files:

```bash
python3 main.py ~/Downloads --apply
```

Enable detailed logging:

```bash
python3 main.py ~/Downloads --dry-run --verbose
```

## Documentation

See USAGE.md for three worked examples and detailed
instructions.

## Safety

Dry-run mode is enabled by default.
Always preview changes before using apply mode.
Avoid organizing project folders or system directories.

## Author

Aritra Mandal

Developed for CrunchyCode Python Internship - Task 2.
