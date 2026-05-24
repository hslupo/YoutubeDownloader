# YoutubeDownloader (Python Rewrite)

Dieses Verzeichnis enthaelt ein neues Python-Projekt als Basis fuer eine schrittweise Neuentwicklung.
Der bestehende .NET-Code bleibt unveraendert und dient als Referenz fuer Feature-Paritaet.

## Ziele

- URL, Playlist und Channel aufloesen
- Downloads per Profil (Qualitaet, Format, Untertitel)
- Spraeter optional GUI (z. B. mit Qt/PySide)

## Schnellstart

```bash
python -m venv .venv
.venv\\Scripts\\activate
python -m pip install -U pip
pip install -e .[dev]
```

Beispiel:

```bash
ytdl-py download "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --output ./downloads
```

GUI starten:

```bash
ytdl-py-gui
```

## Struktur

- `src/youtubedownloader/cli.py`: CLI-Entry mit Typer
- `src/youtubedownloader/resolve.py`: Query/URL-Aufloesung
- `src/youtubedownloader/download.py`: Download-Engine auf Basis yt-dlp
- `src/youtubedownloader/gui.py`: Desktop-GUI auf Basis PySide6
- `src/youtubedownloader/models.py`: Datenmodelle
- `src/youtubedownloader/config.py`: Settings und Profilverwaltung

## Migrationsempfehlung

1. Core-Port zuerst: Aufloesung und Download
2. Danach Tagging und Subtitle/Audio-Merge
3. GUI zuletzt, sobald die Kernpipeline stabil ist
