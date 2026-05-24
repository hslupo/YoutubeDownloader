from youtubedownloader.models import QueryResultKind
from youtubedownloader.resolve import resolve_query


def test_resolve_video_url() -> None:
    result = resolve_query("https://www.youtube.com/watch?v=abc123")
    assert result.kind == QueryResultKind.VIDEO


def test_resolve_search_query() -> None:
    result = resolve_query("lofi hip hop")
    assert result.kind == QueryResultKind.SEARCH
