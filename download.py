import logging
import subprocess
from pathlib import Path

logger = logging.getLogger("app")

def download_via_cli(url: str, output_dir: Path = Path("Downloaded")):
    cmd = [
        "yt-dlp",
        "--cookies-from-browser", "firefox",
        "--js-runtimes", "node",
        "-f", "251/bestaudio/best",
        "--no-playlist",
        "-P", str(output_dir),
        "-o", "%(title)s.%(ext)s",
        "-x",
        "--audio-format", "mp3",
        "--audio-quality", "0",
        "--embed-thumbnail",
        "--convert-thumbnails", "jpg",
        "--embed-metadata",
        "--no-color",
        "--no-progress",
        url,
    ]

    process = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    for line in process.stdout:
        clean_line = line.strip()
        if clean_line:
            logger.info(clean_line)

    process.wait()
    return process.returncode
