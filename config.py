import os
import json
import fnmatch
from datetime import datetime
from typing import List, Optional

CONFIG_FILE_PATH = os.path.join(os.path.expanduser("~"), ".lenconfig.json")

DEFAULT_BLOCKED_FOLDERS = [
    ".git", ".venv", "venv", "__pycache__", "node_modules",
    ".idea", ".vscode", "dist", "build", "target", "*.egg-info",
    "project_snapshots", ".pytest_cache", ".mypy_cache"
]

DEFAULT_BLOCKED_FILES = [
    ".DS_Store", "Thumbs.db", ".env", "*.pyc", "*.pyo", "*.pyd"
]

DEFAULT_INCLUDED_EXTENSIONS = [
    ".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".cpp", ".c", ".h", ".hpp",
    ".cs", ".go", ".rs", ".rb", ".php", ".html", ".css", ".scss", ".json",
    ".yaml", ".yml", ".md", ".txt", ".sql", ".sh", ".bat", ".ps1"
]

class ProjectLensConfig:
    """Configuration settings for ProjectLens / len tool with persistent blocklist."""

    def __init__(self, config_path: Optional[str] = None):
        self.config_path: str = config_path or CONFIG_FILE_PATH
        self.search_path: str = "./"
        self.max_depth: Optional[int] = None
        self.copy_to_clipboard: bool = False
        
        # Blocklists
        self.blocked_folders: List[str] = list(DEFAULT_BLOCKED_FOLDERS)
        self.blocked_files: List[str] = list(DEFAULT_BLOCKED_FILES)
        
        # File extensions to analyze
        self.included_extensions: List[str] = list(DEFAULT_INCLUDED_EXTENSIONS)
        
        # Display and report options
        self.show_file_stats: bool = False
        self.show_extended_stats: bool = False
        self.save_to_file: bool = False
        self.snapshot_folder: str = "project_snapshots"
        self.timestamp: str = datetime.now().strftime('%Y-%m-%d_%H%M%S')
        self.output_filename: str = f"{self.timestamp}.md"

        self.load_config()

    def load_config(self):
        """Load persistent settings (blocked files and folders) from disk."""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    if "blocked_folders" in data and isinstance(data["blocked_folders"], list):
                        loaded_folders = data["blocked_folders"]
                        # Merge with defaults ensuring no duplicates while respecting stored list
                        self.blocked_folders = loaded_folders
                    if "blocked_files" in data and isinstance(data["blocked_files"], list):
                        self.blocked_files = data["blocked_files"]
                    if "included_extensions" in data and isinstance(data["included_extensions"], list):
                        self.included_extensions = data["included_extensions"]
            except (OSError, json.JSONDecodeError):
                pass  # Fall back to defaults on read error

    def save_config(self):
        """Save persistent settings (blocked files and folders) to disk."""
        try:
            data = {
                "blocked_folders": self.blocked_folders,
                "blocked_files": self.blocked_files,
                "included_extensions": self.included_extensions
            }
            with open(self.config_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
            return True
        except OSError:
            return False

    def add_blocked_file(self, pattern: str) -> bool:
        """Add a file name or pattern to blocked files."""
        pattern = pattern.strip()
        if pattern and pattern not in self.blocked_files:
            self.blocked_files.append(pattern)
            self.save_config()
            return True
        return False

    def remove_blocked_file(self, pattern: str) -> bool:
        """Remove a file name or pattern from blocked files."""
        pattern = pattern.strip()
        if pattern in self.blocked_files:
            self.blocked_files.remove(pattern)
            self.save_config()
            return True
        return False

    def add_blocked_folder(self, pattern: str) -> bool:
        """Add a folder name or pattern to blocked folders."""
        pattern = pattern.strip()
        if pattern and pattern not in self.blocked_folders:
            self.blocked_folders.append(pattern)
            self.save_config()
            return True
        return False

    def remove_blocked_folder(self, pattern: str) -> bool:
        """Remove a folder name or pattern from blocked folders."""
        pattern = pattern.strip()
        if pattern in self.blocked_folders:
            self.blocked_folders.remove(pattern)
            self.save_config()
            return True
        return False

    def is_folder_blocked(self, folder_name: str) -> bool:
        """Check if a folder name matches any blocked folder rule."""
        folder_clean = folder_name.strip("/\\")
        for pattern in self.blocked_folders:
            pattern_clean = pattern.strip("/\\")
            if folder_clean == pattern_clean or fnmatch.fnmatch(folder_clean, pattern_clean):
                return True
        return False

    def is_file_blocked(self, file_name: str) -> bool:
        """Check if a file name matches any blocked file rule."""
        for pattern in self.blocked_files:
            if file_name == pattern or fnmatch.fnmatch(file_name, pattern):
                return True
        return False

    @property
    def excluded(self) -> List[str]:
        """Backward compatibility property returning combined blocked list."""
        return self.blocked_folders + self.blocked_files

    def get_output_filepath(self) -> str:
        """Get the full path for the output file."""
        if self.save_to_file:
            return f"{self.snapshot_folder}/{self.output_filename}"
        return self.output_filename