from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any, Callable

import imageio_ffmpeg
from yt_dlp import YoutubeDL

from .config import AppSettings
from .models import DownloadPreference


def _resolve_ffmpeg_location() -> str:
    settings = AppSettings()

    if settings.ffmpeg_path:
        return settings.ffmpeg_path

    system_ffmpeg = shutil.which("ffmpeg")
    if system_ffmpeg:
        return system_ffmpeg

    return imageio_ffmpeg.get_ffmpeg_exe()


def _build_ydl_options(
    output_dir: Path,
    preference: DownloadPreference,
    progress_callback: Callable[[str], None] | None = None,
) -> dict[str, Any]:
    output_template = str(output_dir / "%(title)s [%(id)s].%(ext)s")

    postprocessors = []
    if preference.embed_metadata:
        postprocessors.append({"key": "FFmpegMetadata"})

    progress_hooks: list[Callable[[dict[str, Any]], None]] = []
    if progress_callback is not None:
        def on_progress(progress: dict[str, Any]) -> None:
            status = progress.get("status")
            if status == "downloading":
                downloaded = progress.get("downloaded_bytes") or 0
                total = progress.get("total_bytes") or progress.get("total_bytes_estimate") or 0
                if total:
                    percent = downloaded / total * 100
                    progress_callback(f"Downloading: {percent:.1f}%")
                else:
                    progress_callback("Downloading...")
            elif status == "finished":
                progress_callback("Post-processing...")

        progress_hooks.append(on_progress)

    return {
        "format": preference.quality,
        "outtmpl": output_template,
        "writesubtitles": preference.embed_subtitles,
        "embedsubtitles": preference.embed_subtitles,
        "writethumbnail": preference.write_thumbnail,
        "postprocessors": postprocessors,
        "noplaylist": False,
        "quiet": False,
        "progress_hooks": progress_hooks,
        "ffmpeg_location": _resolve_ffmpeg_location(),
    }


def download(
    query_or_url: str,
    output_dir: Path,
    preference: DownloadPreference,
    progress_callback: Callable[[str], None] | None = None,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    options = _build_ydl_options(output_dir, preference, progress_callback)

    with YoutubeDL(options) as ydl:  # type: ignore[arg-type]
        ydl.download([query_or_url])
