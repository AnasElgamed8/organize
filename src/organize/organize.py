from pathlib import Path
from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer


SUFFIXES = {
    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".webp": "Images",
    ".svg": "Images",
    # Documents
    ".pdf": "Documents",
    ".txt": "Documents",
    ".md": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".csv": "Documents",
    # Archives & Packages
    ".zip": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".deb": "Packages",
    ".rpm": "Packages",
    # Media
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".webm": "Videos",
    ".mp3": "Audio",
    ".flac": "Audio",
    ".wav": "Audio",
    # Executables & Scripts
    ".AppImage": "Executables",
    ".sh": "Scripts",
    # Others
    ".torrent": "Torrents",
}

IGNORE_LIST = [".part", ".download"]


class Organize:
    def __init__(
        self, input_dir: Path, output_dir=None, dry_run=None, dots=None
    ) -> None:
        self.input_dir = input_dir
        if not output_dir:
            self.output_dir = input_dir
        else:
            self.output_dir = output_dir
        self.dry_run = dry_run
        self.dots = dots
        self.move_history = {}

    def sort_files(self):
        """Organize files into type specific folders"""
        # Loop through all the files in downloads directory
        if self.dry_run:
            print("DRY RUN")
        if self.dots:
            print("Ignoring dotfiles")

        for item in self.input_dir.iterdir():
            # Move files, ignore folders
            if item.is_file():
                if self.dots and item.name[0] == ".":
                    continue

                # specify the folder where this suffix is stored
                if item.suffix in SUFFIXES:
                    suffix_dir = self.output_dir / SUFFIXES[item.suffix]
                elif item.suffix in IGNORE_LIST:
                    continue
                else:
                    # Move it to misc if unknown
                    suffix_dir = self.output_dir / "Misc"

                if not self.dry_run:
                    # make it if it doesn't exist
                    suffix_dir.mkdir(exist_ok=True)
                    # save the file to its new location
                    new_location = suffix_dir / item.name
                    if not new_location.exists():
                        item.rename(new_location)
                    else:
                        print(f"File {new_location} already exists, skipping")
                        continue

                new_location = suffix_dir / item.name

                # log changes
                self.move_history[str(item)] = str(new_location)

            # skip directories for now
            elif item.is_dir():
                pass

        print(f"{len(self.move_history)} file(s) found")
        for i in self.move_history:
            print(f"{i} -> {self.move_history[i]}")
