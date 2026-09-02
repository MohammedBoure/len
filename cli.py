import argparse
import os
import sys
from typing import Optional, Tuple, List

def create_parser() -> argparse.ArgumentParser:
    """Create and configure the command-line argument parser."""
    parser = argparse.ArgumentParser(
        prog="len",
        description=(
            "len (ProjectLens) - High-performance project directory tree viewer,\n"
            "statistics analyzer, and customizable blocklist manager."
        ),
        formatter_class=argparse.RawTextHelpFormatter,
        epilog=(
            "Examples:\n"
            "  len                     Scan current directory\n"
            "  len 3                   Scan current directory up to depth 3\n"
            "  len ./src               Scan ./src directory\n"
            "  len ./src 2             Scan ./src up to depth 2\n"
            "  len -c                  Scan current directory and copy output to clipboard\n"
            "  len 3 -c                Scan up to depth 3 and copy to clipboard\n"
            "  len -f secret.txt       Add 'secret.txt' or '*.log' to blocked files\n"
            "  len -F node_modules     Add 'node_modules' to blocked folders\n"
            "  len -rf secret.txt      Remove 'secret.txt' from blocked files\n"
            "  len -rF node_modules    Remove 'node_modules' from blocked folders\n"
            "  len -l                  List all blocked files and folders\n"
        )
    )

    # Positional arguments: [path] [depth] or [depth] [path]
    parser.add_argument(
        "positional_args",
        nargs="*",
        metavar="PATH / DEPTH",
        help="Target directory path and/or depth limit (e.g., 'len', 'len 3', 'len src 2')"
    )

    # Explicit options
    parser.add_argument(
        "-p", "--path",
        dest="explicit_path",
        default=None,
        help="Explicitly specify target project directory path"
    )
    parser.add_argument(
        "-d", "--depth",
        type=int,
        dest="explicit_depth",
        default=None,
        help="Limit directory traversal depth (e.g. 1, 2, 3...)"
    )
    parser.add_argument(
        "-c", "--copy",
        action="store_true",
        default=False,
        help="Copy the generated tree and statistics to the system clipboard"
    )

    # Blocklist management
    parser.add_argument(
        "-f", "--add-file",
        action="append",
        dest="add_files",
        metavar="FILE_PATTERN",
        help="Add a file name or pattern to the blocklist (e.g., -f config.env or -f '*.log')"
    )
    parser.add_argument(
        "-F", "--add-folder",
        action="append",
        dest="add_folders",
        metavar="FOLDER_PATTERN",
        help="Add a folder name or pattern to the blocklist (e.g., -F node_modules)"
    )
    parser.add_argument(
        "-rf", "--remove-file",
        action="append",
        dest="remove_files",
        metavar="FILE_PATTERN",
        help="Remove a file name or pattern from the blocklist"
    )
    parser.add_argument(
        "-rF", "--remove-folder",
        action="append",
        dest="remove_folders",
        metavar="FOLDER_PATTERN",
        help="Remove a folder name or pattern from the blocklist"
    )
    parser.add_argument(
        "-l", "--list-blocked",
        action="store_true",
        default=False,
        help="Display all currently blocked files and folders"
    )

    # Statistics & Report Options
    parser.add_argument(
        "-s", "--show-stats",
        action="store_true",
        default=False,
        help="Show file line count and size statistics inline"
    )
    parser.add_argument(
        "-e", "--show-extended-stats",
        action="store_true",
        default=False,
        help="Show extended statistics (test coverage, documentation, largest files)"
    )
    parser.add_argument(
        "--save-report",
        action="store_true",
        default=False,
        help="Save report to a Markdown file in snapshot folder"
    )
    parser.add_argument(
        "--extensions",
        help="Comma-separated list of file extensions to analyze (e.g., .py,.js,.java)"
    )

    return parser

def resolve_path_and_depth(
    positional_args: List[str],
    explicit_path: Optional[str],
    explicit_depth: Optional[int]
) -> Tuple[str, Optional[int]]:
    """
    Resolve target path and depth limit from positional and explicit arguments.
    Supports:
      len
      len 3
      len ./src
      len ./src 3
      len 3 ./src
    """
    path = explicit_path
    depth = explicit_depth

    # Parse positional arguments
    for arg in positional_args:
        if arg.isdigit() and depth is None:
            depth = int(arg)
        elif path is None:
            path = arg
        elif depth is None and arg.isdigit():
            depth = int(arg)

    # Default path to current directory if not specified
    if path is None:
        path = "."

    return os.path.abspath(path), depth

def parse_arguments(args_list: Optional[List[str]] = None):
    """Parse command-line arguments and return resolved options."""
    parser = create_parser()
    args = parser.parse_args(args_list)

    resolved_path, resolved_depth = resolve_path_and_depth(
        args.positional_args,
        args.explicit_path,
        args.explicit_depth
    )

    args.resolved_path = resolved_path
    args.resolved_depth = resolved_depth

    return args