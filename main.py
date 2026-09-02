import os
import sys

# Ensure local package modules can be imported
package_dir = os.path.dirname(os.path.abspath(__file__))
if package_dir not in sys.path:
    sys.path.insert(0, package_dir)

from config import ProjectLensConfig
from directory_scanner import DirectoryScanner, Colors
from stats_collector import StatsCollector
from report_generator import ReportGenerator
from file_utils import FileUtils
from clipboard import copy_to_clipboard
from cli import parse_arguments

def display_blocked_list(config: ProjectLensConfig, colors: Colors):
    """Print the current list of blocked files and folders."""
    print(f"\n{colors.BOLD}Current Blocklist Configurations:{colors.RESET}")
    print(f"{colors.CYAN}Config location:{colors.RESET} {config.config_path}\n")
    
    print(f"{colors.YELLOW}Blocked Folders ({len(config.blocked_folders)}):{colors.RESET}")
    if config.blocked_folders:
        for folder in sorted(config.blocked_folders, key=str.lower):
            print(f"  📁 {folder}")
    else:
        print("  (None)")

    print(f"\n{colors.YELLOW}Blocked Files ({len(config.blocked_files)}):{colors.RESET}")
    if config.blocked_files:
        for file in sorted(config.blocked_files, key=str.lower):
            print(f"  📄 {file}")
    else:
        print("  (None)")
    print()

def main():
    """Main execution function for len / ProjectLens."""
    args = parse_arguments()
    config = ProjectLensConfig()
    colors = Colors()

    # Track if user performed blocklist configuration operations
    performed_config_action = False

    # 1. Handle adding files to blocklist
    if args.add_files:
        for pattern in args.add_files:
            if config.add_blocked_file(pattern):
                print(f"{colors.GREEN}✓ Added file to blocklist:{colors.RESET} {pattern}")
            else:
                print(f"{colors.YELLOW}ℹ File pattern already in blocklist:{colors.RESET} {pattern}")
        performed_config_action = True

    # 2. Handle adding folders to blocklist
    if args.add_folders:
        for pattern in args.add_folders:
            if config.add_blocked_folder(pattern):
                print(f"{colors.GREEN}✓ Added folder to blocklist:{colors.RESET} {pattern}")
            else:
                print(f"{colors.YELLOW}ℹ Folder pattern already in blocklist:{colors.RESET} {pattern}")
        performed_config_action = True

    # 3. Handle removing files from blocklist
    if args.remove_files:
        for pattern in args.remove_files:
            if config.remove_blocked_file(pattern):
                print(f"{colors.GREEN}✓ Removed file from blocklist:{colors.RESET} {pattern}")
            else:
                print(f"{colors.RED}✗ File pattern not found in blocklist:{colors.RESET} {pattern}")
        performed_config_action = True

    # 4. Handle removing folders from blocklist
    if args.remove_folders:
        for pattern in args.remove_folders:
            if config.remove_blocked_folder(pattern):
                print(f"{colors.GREEN}✓ Removed folder from blocklist:{colors.RESET} {pattern}")
            else:
                print(f"{colors.RED}✗ Folder pattern not found in blocklist:{colors.RESET} {pattern}")
        performed_config_action = True

    # 5. Handle displaying blocklist
    if args.list_blocked:
        display_blocked_list(config, colors)
        return

    # If only blocklist actions were executed and no explicit path/depth/copy requested, we can exit cleanly
    if performed_config_action and not args.positional_args and not args.copy and not args.show_stats:
        print(f"\n{colors.CYAN}Tip:{colors.RESET} Run 'len' to view tree with updated blocklist or 'len -l' to view all blocked items.\n")
        return

    # Configure scanner settings
    config.search_path = args.resolved_path
    config.max_depth = args.resolved_depth
    config.copy_to_clipboard = args.copy
    config.show_file_stats = args.show_stats
    config.show_extended_stats = args.show_extended_stats
    config.save_to_file = args.save_report
    if args.extensions:
        config.included_extensions = [ext.strip() for ext in args.extensions.split(",") if ext.strip()]

    if not os.path.exists(config.search_path):
        print(f"{colors.RED}Error: Path does not exist -> {config.search_path}{colors.RESET}")
        return

    if not os.path.isdir(config.search_path):
        print(f"{colors.RED}Error: Path is not a directory -> {config.search_path}{colors.RESET}")
        return

    stats_collector = StatsCollector()
    scanner = DirectoryScanner(config, stats_collector)
    report_generator = ReportGenerator(config, stats_collector)

    # Print header
    root_basename = os.path.basename(config.search_path) or config.search_path
    depth_label = f" [Depth: {config.max_depth}]" if config.max_depth is not None else ""
    print(f"{colors.BOLD}{config.search_path}{depth_label}{colors.RESET}")
    print(f"{colors.BLUE}{root_basename}/{colors.RESET}")

    output_lines = []
    # Collect clean text header
    clipboard_lines = [
        f"{config.search_path}{depth_label}",
        f"{root_basename}/"
    ]

    try:
        entries = os.listdir(config.search_path)
        dirs = [
            d for d in entries
            if os.path.isdir(os.path.join(config.search_path, d))
            and not config.is_folder_blocked(d)
        ]
        files = [
            f for f in entries
            if os.path.isfile(os.path.join(config.search_path, f))
            and not config.is_file_blocked(f)
        ]
        dirs.sort(key=str.lower)
        files.sort(key=str.lower)
        all_entries = dirs + files
    except OSError as e:
        print(f"{colors.RED}Error: {e}{colors.RESET}")
        return

    max_name_length = max((len(entry) for entry in all_entries), default=0) if all_entries else 0
    can_recurse_deeper = (config.max_depth is None) or (config.max_depth > 1)

    for i, dir_name in enumerate(dirs):
        dir_path = os.path.join(config.search_path, dir_name)
        is_last_top = (i == len(dirs) - 1 and len(files) == 0)
        pointer = "└── " if is_last_top else "├── "

        if can_recurse_deeper:
            sub_output = scanner.print_directory_tree(
                dir_path,
                prefix="",
                current_depth=2,
                max_depth=config.max_depth,
                is_root=False
            )
            output_lines.extend(sub_output)
            clipboard_lines.extend(sub_output)
        else:
            stats_collector.increment_folders()
            line = f"{pointer}{colors.BLUE}{dir_name}/{colors.RESET}"
            line_clean = f"{pointer}{dir_name}/"
            print(line)
            output_lines.append(line_clean)
            clipboard_lines.append(line_clean)

    for i, file_name in enumerate(files):
        file_path = os.path.join(config.search_path, file_name)
        pointer = "└── " if i == len(files) - 1 else "├── "
        stats_collector.increment_files()

        display = f"{pointer}{file_name:<{max_name_length}}"
        display_clean = f"{pointer}{file_name:<{max_name_length}}"

        if config.show_file_stats:
            lines, size, is_test, is_documented = FileUtils.get_file_stats(
                file_path, config.included_extensions
            )
            if lines is not None and size is not None:
                stats_collector.update_stats(file_name, lines, size, is_test, is_documented)
                display += f" {colors.GRAY}[{lines} lines, {FileUtils.format_size(size)}]{colors.RESET}"
                display_clean += f" [{lines} lines, {FileUtils.format_size(size)}]"

        print(display)
        output_lines.append(display_clean)
        clipboard_lines.append(display_clean)

    if config.show_file_stats:
        summary_text = stats_collector.get_summary(config.show_extended_stats)
        print(f"\n{summary_text}")
        clipboard_lines.append(f"\n{summary_text}")

    # Handle Copy to Clipboard
    if config.copy_to_clipboard:
        full_text = "\n".join(clipboard_lines)
        success = copy_to_clipboard(full_text)
        if success:
            print(f"\n{colors.GREEN}📋 Tree successfully copied to clipboard!{colors.RESET}")
        else:
            print(f"\n{colors.YELLOW}⚠️  Could not access clipboard automatically.{colors.RESET}")

    # Save report if requested
    if config.save_to_file:
        report_generator.save_report(config.search_path, output_lines)

if __name__ == "__main__":
    main()