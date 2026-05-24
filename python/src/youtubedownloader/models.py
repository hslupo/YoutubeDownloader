from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class QueryResultKind(str, Enum):
    VIDEO = "video"
    PLAYLIST = "playlist"
    CHANNEL = "channel"
    SEARCH = "search"


class QueryResult(BaseModel):
    kind: QueryResultKind
    query: str
    resolved_url: str | None = None


class DownloadPreference(BaseModel):
    quality: str = Field(default="best", description="yt-dlp format selector")
    embed_subtitles: bool = True
    embed_metadata: bool = True
    write_thumbnail: bool = False
