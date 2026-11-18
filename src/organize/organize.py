from pathlib import Path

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
    ".mp4": "Video",
    ".mkv": "Video",
    ".webm": "Video",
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
    def __init__(self, input_dir: Path, output_dir=None, dry_run=False) -> None:
        self.input_dir = input_dir
        if not output_dir:
            self.output_dir = input_dir

    def sort_files(self):
        """Organize files into type specific folders"""
        # Loop through all the files in downloads directory
        for item in self.input_dir.iterdir():
            # Move files, ignore folders
            if item.is_file():
                # specify the folder where this suffix is stored
                if item.suffix in SUFFIXES:
                    suffix_dir = self.output_dir / SUFFIXES[item.suffix]
                elif item.suffix in IGNORE_LIST:
                    continue
                else:
                    # Move it to misc if unknown
                    suffix_dir = self.output_dir / "Misc"
                # make it if it doesn't exist
                suffix_dir.mkdir(exist_ok=True)
                # save the file to its new location
                new_location = suffix_dir / item.name
                item.rename(new_location)

                print(f"moved {item} to {new_location}")
            elif item.is_dir():
                pass
