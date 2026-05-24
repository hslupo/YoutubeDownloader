from __future__ import annotations

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    default_output_dir: Path = Path("downloads")
    ffmpeg_path: str | None = None

    model_config = SettingsConfigDict(
        env_prefix="YTDL_",
        env_file=".env",
        env_file_encoding="utf-8",
    )
