from __future__ import annotations

import re

from .models import QueryResult, QueryResultKind

_YT_HOST_PATTERN = re.compile(r"(?:youtube\.com|youtu\.be)", re.IGNORECASE)


def resolve_query(query: str) -> QueryResult:
    query = query.strip()

    if _YT_HOST_PATTERN.search(query):
        if "list=" in query:
            kind = QueryResultKind.PLAYLIST
        elif "/@" in query or "/channel/" in query or "/c/" in query:
            kind = QueryResultKind.CHANNEL
        else:
            kind = QueryResultKind.VIDEO
        return QueryResult(kind=kind, query=query, resolved_url=query)

    return QueryResult(kind=QueryResultKind.SEARCH, query=query, resolved_url=None)
