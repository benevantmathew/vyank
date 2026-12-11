import argparse
import shutil
import tkinter as tk
from tkinter import messagebox

from vyank.application.config import Config
from vyank.basic_functions.settings import get_user_settings_path, load_ui_settings
from vyank.gui.gui import YTubeDownloaderGUI


def ensure_ffmpeg_available():
    """Return True when ffmpeg is available on PATH."""
    if shutil.which("ffmpeg"):
        return True

    messagebox.showwarning(
        "FFmpeg not found",
        "FFmpeg is required for merging video and audio downloads. "
        "Install ffmpeg and make sure it is available on PATH.",
    )
    return False


def parse_args(argv=None):
    """Parse command-line arguments (per-run UI overrides only)."""
    parser = argparse.ArgumentParser(
        prog="vyank",
        description="Tkinter YouTube downloader for videos, audio, playlists, and channels.",
    )
    parser.add_argument("-v", "--version", action="version", version=f"version {Config.VERSION}")
    parser.add_argument(
        "--theme", choices=["dark", "light"], help="override the GUI theme for this run"
    )
    parser.add_argument("--font_size", type=int, help="override the GUI font size for this run")
    parser.add_argument(
        "--zoom",
        "--tk_scaling",
        dest="tk_scaling",
        type=float,
        help="override Tk scaling for this run",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    ui_settings = load_ui_settings(
        get_user_settings_path(),
        {
            "theme": args.theme,
            "font_size": args.font_size,
            "tk_scaling": args.tk_scaling,
        },
    )

    root = tk.Tk()
    root.tk.call("tk", "scaling", ui_settings["tk_scaling"])
    YTubeDownloaderGUI(root, ui_settings)
    # Checked after the GUI is themed so the warning dialog matches the theme.
    ensure_ffmpeg_available()
    root.mainloop()


if __name__ == "__main__":
    main()
