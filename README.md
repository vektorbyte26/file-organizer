# file-organizer

A small utility for previewing how files could be organized into folders by extension.

## Requirements

Python 3. No external dependencies.

## Usage

```bash
python organize.py .
```

Pass the path of the directory you want to inspect. The script lists proposed destinations for files in that directory without moving or deleting anything.

For example:

```text
report.pdf -> pdf/report.pdf
photo.JPG -> jpg/photo.JPG
```

Files without extensions are assigned to `other/`. Subdirectories are ignored.

`rules.json` contains draft settings for a future version. The current preview does not read these settings.
