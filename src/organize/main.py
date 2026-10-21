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
    def __init__(self) -> None:
        self.downloads_dir = Path.home() / "Downloads"

    def sort_files(self):
        """Organize files into type specific folders"""
        # Loop through all the files in downloads directory
        for item in self.downloads_dir.iterdir():
            # Move files, ignore folders
            if item.is_file():
                # specify the folder where this suffix is stored
                if item.suffix in SUFFIXES:
                    suffix_dir = self.downloads_dir / SUFFIXES[item.suffix]
                elif item.suffix in IGNORE_LIST:
                    continue
                else:
                    # Move it to misc if unknown
                    suffix_dir = self.downloads_dir / "Misc"
                # make it if it doesn't exist
                suffix_dir.mkdir(exist_ok=True)
                # save the file to its new location
                new_location = suffix_dir / item.name
                item.rename(new_location)

                print(f"moved {item} to {new_location}")
            elif item.is_dir():
                pass


if __name__ == "__main__":
    o = Organize()
    o.sort_files()
