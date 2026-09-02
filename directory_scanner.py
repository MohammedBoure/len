import os
import re
from typing import List, Optional
from file_utils import FileUtils

class Colors:
    """ANSI color codes for console output."""
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    CYAN = '\033[96m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    RESET = '\033[0m'
    GRAY = '\033[90m'

    @staticmethod
    def strip_ansi(text: str) -> str:
        """Remove ANSI color escape sequences from string."""
        ansi_regex = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
        return ansi_regex.sub('', text)


class DirectoryScanner:
    """Handles directory traversal, depth control, filtering, and tree printing."""

    def __init__(self, config, stats_collector):
        self.config = config
        self.stats_collector = stats_collector
        self.colors = Colors()

    def print_directory_tree(
        self,
        startpath: str,
        prefix: str = "",
        current_depth: int = 1,
        max_depth: Optional[int] = None,
        is_root: bool = False
    ) -> List[str]:
        """
        Traverse and print directory tree up to max_depth, filtering blocked files/folders.
        Returns a list of clean text lines (without ANSI codes).
        """
        try:
            real_startpath = os.path.abspath(startpath)
            entries = os.listdir(real_startpath)
            
            # Filter entries using config rules
            dirs = [
                d for d in entries
                if os.path.isdir(os.path.join(real_startpath, d))
                and not self.config.is_folder_blocked(d)
            ]
            files = [
                f for f in entries
                if os.path.isfile(os.path.join(real_startpath, f))
                and not self.config.is_file_blocked(f)
            ]
            
            dirs.sort(key=str.lower)
            files.sort(key=str.lower)
            all_entries = dirs + files
            
            if not is_root:
                self.stats_collector.increment_folders()
        except OSError as e:
            line = f"{prefix}└── [Error: {e}]"
            print(f"{self.colors.RED}{line}{self.colors.RESET}")
            return [line]

        output_lines = []
        folder_lines = 0
        folder_size = 0
        folder_file_count = 0

        if not is_root:
            pointer = "└── " if len(all_entries) == 0 else "├── "
            folder_name = os.path.basename(real_startpath)
            line = f"{prefix}{pointer}{self.colors.BLUE}{folder_name}/{self.colors.RESET}"
            print(line)
            output_lines.append(f"{prefix}{pointer}{folder_name}/")
            prefix += "│   " if pointer == "├── " else "    "

        # Check if we should recurse deeper or stop at max_depth
        can_recurse_deeper = (max_depth is None) or (current_depth < max_depth)

        max_name_length = max((len(entry) for entry in all_entries), default=0) if all_entries else 0

        for i, entry in enumerate(all_entries):
            entry_path = os.path.join(real_startpath, entry)
            is_dir = os.path.isdir(entry_path)
            is_last = (i == len(all_entries) - 1)
            pointer = "└── " if is_last else "├── "

            if is_dir:
                if can_recurse_deeper:
                    sub_output = self.print_directory_tree(
                        entry_path,
                        prefix=prefix,
                        current_depth=current_depth + 1,
                        max_depth=max_depth,
                        is_root=False
                    )
                    output_lines.extend(sub_output)
                else:
                    # Show directory name without descending into it
                    self.stats_collector.increment_folders()
                    line = f"{prefix}{pointer}{self.colors.BLUE}{entry}/{self.colors.RESET}"
                    print(line)
                    output_lines.append(f"{prefix}{pointer}{entry}/")
            else:
                self.stats_collector.increment_files()
                display = f"{prefix}{pointer}{entry:<{max_name_length}}"
                display_clean = f"{prefix}{pointer}{entry:<{max_name_length}}"
                
                if self.config.show_file_stats:
                    lines, size, is_test, is_documented = FileUtils.get_file_stats(
                        entry_path, self.config.included_extensions
                    )
                    if lines is not None and size is not None:
                        self.stats_collector.update_stats(entry, lines, size, is_test, is_documented)
                        folder_lines += lines
                        folder_size += size
                        folder_file_count += 1
                        display += f" {self.colors.GRAY}[{lines} lines, {FileUtils.format_size(size)}]{self.colors.RESET}"
                        display_clean += f" [{lines} lines, {FileUtils.format_size(size)}]"
                
                print(display)
                output_lines.append(display_clean)

        if folder_file_count > 0:
            stats_line = (
                f"{prefix}    {self.colors.YELLOW}"
                f"({folder_file_count} files, {folder_lines} lines, {FileUtils.format_size(folder_size)})"
                f"{self.colors.RESET}"
            )
            stats_line_clean = f"{prefix}    ({folder_file_count} files, {folder_lines} lines, {FileUtils.format_size(folder_size)})"
            print(stats_line)
            output_lines.append(stats_line_clean)

        return output_lines