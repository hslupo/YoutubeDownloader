from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import QThread, Signal
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QFileDialog,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QPlainTextEdit,
    QWidget,
)

if __package__ in (None, ""):
    # Support direct execution: python path/to/gui.py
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


class DownloadWorker(QThread):
    status_changed = Signal(str)
    failed = Signal(str)
    done = Signal()

    def __init__(self, query: str, output_dir: Path, preference: DownloadPreference) -> None:
        super().__init__()
        self.query = query
        self.output_dir = output_dir
        self.preference = preference

    def run(self) -> None:
        try:
            resolved = resolve_query(self.query)
            source = resolved.resolved_url or f"ytsearch1:{resolved.query}"
            self.status_changed.emit(f"Source: {source}")
            download(source, self.output_dir, self.preference, self.status_changed.emit)
            self.done.emit()
        except Exception as ex:  # pragma: no cover
            self.failed.emit(str(ex))


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("YoutubeDownloader (Python)")
        self.resize(860, 520)

        self._worker: DownloadWorker | None = None
        self._settings = AppSettings()

        root = QWidget(self)
        self.setCentralWidget(root)

        layout = QGridLayout(root)

        self.query_input = QLineEdit()
        self.query_input.setPlaceholderText("YouTube URL or search query")

        self.output_input = QLineEdit(str(self._settings.default_output_dir))
        browse_button = QPushButton("Browse")
        browse_button.clicked.connect(self._browse_output)

        output_row = QHBoxLayout()
        output_row.addWidget(self.output_input)
        output_row.addWidget(browse_button)

        self.quality_combo = QComboBox()
        self.quality_combo.addItems(["best", "bestvideo+bestaudio/best", "worst"])

        self.subtitles_check = QCheckBox("Embed subtitles")
        self.subtitles_check.setChecked(True)

        self.metadata_check = QCheckBox("Embed metadata")
        self.metadata_check.setChecked(True)

        self.thumbnail_check = QCheckBox("Write thumbnail")

        self.start_button = QPushButton("Start download")
        self.start_button.clicked.connect(self._start_download)

        self.log = QPlainTextEdit()
        self.log.setReadOnly(True)

        row = 0
        layout.addWidget(QLabel("Query"), row, 0)
        layout.addWidget(self.query_input, row, 1)

        row += 1
        layout.addWidget(QLabel("Output folder"), row, 0)
        layout.addLayout(output_row, row, 1)

        row += 1
        layout.addWidget(QLabel("Quality"), row, 0)
        layout.addWidget(self.quality_combo, row, 1)

        row += 1
        layout.addWidget(self.subtitles_check, row, 1)

        row += 1
        layout.addWidget(self.metadata_check, row, 1)

        row += 1
        layout.addWidget(self.thumbnail_check, row, 1)

        row += 1
        layout.addWidget(self.start_button, row, 1)

        row += 1
        layout.addWidget(QLabel("Log"), row, 0)
        layout.addWidget(self.log, row, 1)

        layout.setColumnStretch(1, 1)

    def _browse_output(self) -> None:
        selected = QFileDialog.getExistingDirectory(self, "Select output directory")
        if selected:
            self.output_input.setText(selected)

    def _start_download(self) -> None:
        query = self.query_input.text().strip()
        if not query:
            QMessageBox.warning(self, "Missing query", "Please enter a URL or search query.")
            return

        output_dir = Path(self.output_input.text().strip() or self._settings.default_output_dir)
        preference = DownloadPreference(
            quality=self.quality_combo.currentText(),
            embed_subtitles=self.subtitles_check.isChecked(),
            embed_metadata=self.metadata_check.isChecked(),
            write_thumbnail=self.thumbnail_check.isChecked(),
        )

        self.start_button.setEnabled(False)
        self.log.clear()
        self.log.appendPlainText("Starting download...")

        self._worker = DownloadWorker(query, output_dir, preference)
        self._worker.status_changed.connect(self.log.appendPlainText)
        self._worker.failed.connect(self._on_failed)
        self._worker.done.connect(self._on_done)
        self._worker.start()

    def _on_failed(self, message: str) -> None:
        self.log.appendPlainText(f"Error: {message}")
        self.start_button.setEnabled(True)

    def _on_done(self) -> None:
        self.log.appendPlainText("Done.")
        self.start_button.setEnabled(True)


def main() -> None:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
