"""Copy the finished front page to the make.fun output directory."""

import os
from pathlib import Path
from shutil import copyfile


def main():
    source = Path(__file__).resolve().with_name("entry.png")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination = output_dir / source.name
    if destination.resolve() == source and source.is_file():
        return
    output_dir.mkdir(parents=True, exist_ok=True)
    copyfile(source, destination)


if __name__ == "__main__":
    main()
