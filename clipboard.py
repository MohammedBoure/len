import sys
import subprocess
from typing import Optional

def copy_to_clipboard(text: str) -> bool:
    """
    Copy text to system clipboard across platforms without external dependencies.
    Supports Windows (clip.exe / powershell), macOS (pbcopy), Linux (xclip / xsel / wl-copy).
    """
    if not text:
        return False

    # 1. Windows: Use clip.exe or PowerShell Set-Clipboard
    if sys.platform.startswith('win'):
        try:
            # clip.exe accepts UTF-16LE or UTF-8
            process = subprocess.Popen('clip', stdin=subprocess.PIPE, shell=True)
            process.communicate(text.encode('utf-16le'))
            if process.returncode == 0:
                return True
        except Exception:
            pass

        try:
            # PowerShell fallback
            process = subprocess.Popen(
                ['powershell', '-NoProfile', '-Command', 'Set-Clipboard -Value $input'],
                stdin=subprocess.PIPE,
                text=True,
                encoding='utf-8'
            )
            process.communicate(text)
            if process.returncode == 0:
                return True
        except Exception:
            pass

    # 2. macOS: Use pbcopy
    elif sys.platform == 'darwin':
        try:
            process = subprocess.Popen('pbcopy', stdin=subprocess.PIPE)
            process.communicate(text.encode('utf-8'))
            if process.returncode == 0:
                return True
        except Exception:
            pass

    # 3. Linux / Unix: Use xclip, xsel, or wl-copy
    else:
        for cmd in [['wl-copy'], ['xclip', '-selection', 'clipboard'], ['xsel', '-b']]:
            try:
                process = subprocess.Popen(cmd, stdin=subprocess.PIPE)
                process.communicate(text.encode('utf-8'))
                if process.returncode == 0:
                    return True
            except Exception:
                continue

    # 4. Optional Tkinter Fallback
    try:
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()
        root.clipboard_clear()
        root.clipboard_append(text)
        root.update()  # keeps clipboard after window is destroyed
        root.destroy()
        return True
    except Exception:
        pass

    return False
