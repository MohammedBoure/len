# len (ProjectLens)

**len (ProjectLens)** is a fast, lightweight, and customizable command-line tool designed to generate clean directory trees, manage persistent file/folder blocklists, control traversal depth, collect detailed code statistics, and quickly copy results to your clipboard for easy sharing.

---

## 🚀 Key Features

- 🌳 **Directory Tree Generation**: Instant visual hierarchy of any project directory.
- 🔢 **Customizable Depth**: Limit traversal depth easily (e.g. `len 3`, `len ./src 2`, or `len -d 3`).
- 🚫 **Persistent Blocklist Management**:
  - Add blocked files: `len -f [file_name_or_pattern]`
  - Add blocked folders: `len -F [folder_name_or_pattern]`
  - Remove blocked files: `len -rf [file_name_or_pattern]`
  - Remove blocked folders: `len -rF [folder_name_or_pattern]`
  - List blocked items: `len -l` or `len --list-blocked`
- 📋 **Copy to Clipboard (`-c`)**: One-flag copy of the generated clean tree output directly to your system clipboard (Windows, macOS, Linux).
- 📊 **Code & File Statistics (`-s`, `-e`)**: Line counts, file sizes, file types summary, test & documentation coverage.
- ⚡ **Seamless Windows CMD & PowerShell Support**: Instant execution via `len` command or native script wrappers (`len.cmd`, `len.ps1`).

---

## 📦 Installation & Setup

### Option 1: Quick Install via pip (Recommended for Global `len` Command)

Run in PowerShell or CMD inside the project directory:

```bash
pip install -e .
```

Or run the included one-click installer:
- **PowerShell**: `.\install.ps1`
- **CMD**: `install.bat`

Once installed, you can run `len` from anywhere in any terminal!

### Option 2: Run Without Installation

- **PowerShell**: `.\len.ps1 [options]`
- **CMD**: `len.cmd [options]`
- **Python**: `python main.py [options]` or `python -m len [options]`

---

## 💻 Usage & Examples

### 1. View Directory Tree
```bash
# Scan current directory (full depth)
len

# Scan a specific directory
len D:\my-project
len ./src
```

### 2. Control Depth
```bash
# Scan current directory up to depth 3
len 3

# Scan a specific folder up to depth 2
len ./src 2
len 2 ./src
len ./src -d 2
```

### 3. Block Files & Folders
Blocked files and folders are saved persistently in `~/.lenconfig.json` and are skipped during tree generation.

```bash
# Block a file or pattern
len -f secret.env
len -f "*.log"

# Block a folder or pattern
len -F node_modules
len -F "temp_*"

# Remove a file from the blocklist
len -rf secret.env

# Remove a folder from the blocklist
len -rF node_modules

# View all currently blocked files and folders
len -l
```

### 4. Copy Tree to Clipboard (`-c`)
```bash
# Copy tree of current directory to clipboard
len -c

# Copy tree of current directory up to depth 3
len 3 -c

# Copy tree of a specific directory
len ./src 2 -c
```

### 5. File Statistics & Reports
```bash
# Show file lines and sizes inline
len -s

# Show extended stats (test/documentation coverage, top largest files)
len -s -e

# Save Markdown report to project_snapshots/
len --save-report
```

---

## 🛠️ CLI Options Reference

| Option / Flag | Alias | Description |
| :--- | :--- | :--- |
| `[PATH]` | | Project directory path (defaults to `.`) |
| `[DEPTH]` | `-d`, `--depth` | Maximum directory traversal depth (e.g., `1`, `2`, `3`) |
| `-c` | `--copy` | Copy output tree to system clipboard |
| `-f <pattern>` | `--add-file` | Add file name or pattern to blocklist |
| `-F <pattern>` | `--add-folder` | Add folder name or pattern to blocklist |
| `-rf <pattern>` | `--remove-file` | Remove file name or pattern from blocklist |
| `-rF <pattern>` | `--remove-folder` | Remove folder name or pattern from blocklist |
| `-l` | `--list-blocked` | Display current blocklist rules |
| `-s` | `--show-stats` | Show file lines and sizes inline |
| `-e` | `--show-extended-stats` | Show extended code statistics |
| `--save-report` | | Save report as Markdown file in `project_snapshots/` |
| `-h` | `--help` | Display help and usage manual |

---

## 📁 Project Architecture & Files

This repository is structured modularly to allow easy maintenance, testing, and isolated development:

| File | Purpose |
| :--- | :--- |
| [`.gitignore`](file:///D:/git/len/.gitignore) | Git ignore configuration for Python cache, virtual environments, and build artifacts. |
| [`cli.py`](file:///D:/git/len/cli.py) | Command-line interface argument parser and positional depth/path resolver. |
| [`clipboard.py`](file:///D:/git/len/clipboard.py) | Cross-platform system clipboard integration (Windows `clip`, macOS `pbcopy`, Linux `xclip`/`wl-copy`). |
| [`config.py`](file:///D:/git/len/config.py) | Configuration manager with persistent JSON storage (`~/.lenconfig.json`) and pattern matching. |
| [`directory_scanner.py`](file:///D:/git/len/directory_scanner.py) | Recursive directory traversal, depth limit enforcement, blocklist filtering, and ANSI styling. |
| [`file_utils.py`](file:///D:/git/len/file_utils.py) | File helper functions for size formatting, line counting, docstrings, and test file detection. |
| [`main.py`](file:///D:/git/len/main.py) | Main application entry point orchestrating CLI options, scanning, clipboard, and outputs. |
| [`__main__.py`](file:///D:/git/len/__main__.py) | Module execution entry point enabling `python -m len` / `python -m ProjectLens`. |
| [`report_generator.py`](file:///D:/git/len/report_generator.py) | Generates and exports structured Markdown snapshot reports. |
| [`stats_collector.py`](file:///D:/git/len/stats_collector.py) | Aggregates project statistics (file counts, lines of code, extensions, coverage). |
| [`pyproject.toml`](file:///D:/git/len/pyproject.toml) | Modern Python package configuration and console script entry point definition (`len`). |
| [`setup.py`](file:///D:/git/len/setup.py) | Standard setuptools configuration for backward-compatible packaging. |
| [`len.cmd`](file:///D:/git/len/len.cmd) | Native Windows Command Prompt batch launcher wrapper. |
| [`len.ps1`](file:///D:/git/len/len.ps1) | Native Windows PowerShell script launcher wrapper. |
| [`install.bat`](file:///D:/git/len/install.bat) | One-click Windows CMD installer script. |
| [`install.ps1`](file:///D:/git/len/install.ps1) | One-click Windows PowerShell installer script. |
| [`README.md`](file:///D:/git/len/README.md) | Comprehensive project documentation and directory guide. |

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.