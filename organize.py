# Generated with ChatGPT
import argparse
from pathlib import Path


def plan(folder):
    for item in sorted(Path(folder).iterdir()):
        if item.is_file():
            category = item.suffix.lower().lstrip(".") or "other"
            print(f"{item.name} -> {category}/{item.name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Preview file organization")
    parser.add_argument("folder")
    plan(parser.parse_args().folder)
