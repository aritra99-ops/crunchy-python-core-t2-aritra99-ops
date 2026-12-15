# File Organizer - Usage Guide

## Requirements

- Python 3.12 recommended
- No external Python libraries required

## Getting Started

Open a terminal inside the project directory.

View all available commands:

```bash
python3 main.py --help
```

## Prepare Sample Files

Create a separate folder for testing:

```bash
mkdir -p usage-demo
touch usage-demo/photo.jpg usage-demo/report.pdf
```

## Example 1: Dry Run

Preview file organization without moving any files.

```bash
python3 main.py usage-demo --dry-run
```

Expected output:

```text
INFO: Would move: photo.jpg -> usage-demo/Images/photo.jpg
INFO: Would move: report.pdf -> usage-demo/Documents/report.pdf
INFO: Dry run complete: 2 file(s).
INFO: No files were changed.
```

## Example 2: Organize Files

Move files into their respective category folders.

```bash
python3 main.py usage-demo --apply
```

Expected folder structure:

```text
usage-demo/
    Images/
        photo.jpg
    Documents/
        report.pdf
```

## Example 3: Verbose Logging

Create another sample file:

```bash
touch usage-demo/song.mp3
```

Preview changes with detailed debug messages:

```bash
python3 main.py usage-demo --dry-run --verbose
```

Expected output:

```text
DEBUG: Processing: song.mp3
INFO: Would move: song.mp3 -> usage-demo/Music/song.mp3
INFO: Dry run complete: 1 file(s).
INFO: No files were changed.
```

## Custom Configuration

Edit config.ini to customize file categories.

To use a specific configuration file:

```bash
python3 main.py usage-demo --config config.ini --dry-run
```

## Error Handling

The tool reports errors for missing folders, invalid
paths, configuration problems and file movement failures.

Duplicate filenames receive a numbered suffix.

## Safety

Dry-run mode is enabled by default.
Files are moved only when --apply is specified.
Hidden files and symbolic links are skipped.
Always preview changes before applying them.
