import argparse
from pathlib import Path

from organize.organize import Organize


def main():
    parser = argparse.ArgumentParser(
        prog="Organize",
        description="A small CLI program that organizes your directory of choice",
    )

    parser.add_argument(
        "--input_dir",
        "-i",
        help="Path of the directory to organize",
        default=Path.home() / "Downloads",
        type=Path,
    )
    parser.add_argument(
        "--output_dir", "-o", help="Path of the output directory", type=Path
    )
    parser.add_argument("--dry-run", "-d", help="Dry run", action="store_true")

    parser.add_argument(
        "--include_dotfiles",
        help="Whether to organize files starting with a dot",
        action="store_false",
    )
    args = parser.parse_args()

    program = Organize(
        args.input_dir, args.output_dir, args.dry_run, args.include_dotfiles
    )
    program.sort_files()


if __name__ == "__main__":
    main()
