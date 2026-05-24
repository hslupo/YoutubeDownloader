from __future__ import annotations

from pathlib import Path
import sys

import typer
from rich.console import Console

if __package__ in (None, ""):
    # Support direct execution: python path/to/cli.py
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from youtubedownloader.config import AppSettings
    from youtubedownloader.download import download
    from youtubedownloader.models import DownloadPreference
    from youtubedownloader.resolve import resolve_query
else:
    from .config import AppSettings
    from .download import download
    from .models import DownloadPreference
    from .resolve import resolve_query

app = typer.Typer(help="YoutubeDownloader Python CLI", no_args_is_help=True)
console = Console()


@app.command()
def resolve(query: str) -> None:
    result = resolve_query(query)
    console.print(f"Kind: [bold]{result.kind.value}[/bold]")
    console.print(f"Query: {result.query}")
    console.print(f"Resolved URL: {result.resolved_url or '-'}")


@app.command()
def download_cmd(
    query: str = typer.Argument(..., help="URL oder Suchbegriff"),
    output: Path | None = typer.Option(None, "--output", "-o", help="Ausgabeordner"),
    quality: str = typer.Option("best", help="yt-dlp Formatselector"),
    no_subtitles: bool = typer.Option(False, help="Untertitel nicht einbetten"),
    no_metadata: bool = typer.Option(False, help="Metadaten nicht einbetten"),
    thumbnail: bool = typer.Option(False, help="Thumbnail speichern"),
) -> None:
    settings = AppSettings()

    preference = DownloadPreference(
        quality=quality,
        embed_subtitles=not no_subtitles,
        embed_metadata=not no_metadata,
        write_thumbnail=thumbnail,
    )

    target_dir = output or settings.default_output_dir
    resolved = resolve_query(query)

    source = resolved.resolved_url or f"ytsearch1:{resolved.query}"
    console.print(f"Starte Download in [bold]{target_dir}[/bold]...")
    download(source, target_dir, preference)
    console.print("Fertig.")


@app.command(name="download")
def download_alias(
    query: str = typer.Argument(..., help="URL oder Suchbegriff"),
    output: Path | None = typer.Option(None, "--output", "-o", help="Ausgabeordner"),
    quality: str = typer.Option("best", help="yt-dlp Formatselector"),
    no_subtitles: bool = typer.Option(False, help="Untertitel nicht einbetten"),
    no_metadata: bool = typer.Option(False, help="Metadaten nicht einbetten"),
    thumbnail: bool = typer.Option(False, help="Thumbnail speichern"),
) -> None:
    download_cmd(query, output, quality, no_subtitles, no_metadata, thumbnail)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        sys.argv.append("--help")
    app()
