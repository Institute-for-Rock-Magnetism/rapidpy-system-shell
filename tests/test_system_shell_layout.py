import unittest
from pathlib import Path
import sys

from PySide6 import QtWidgets

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from system_shell import app
from rapidpy_common.glass import apply_glassmorphism_theme


class LayoutTests(unittest.TestCase):
    def test_minimum_size(self):
        qt = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        apply_glassmorphism_theme(qt)
        window = app.MainWindow()
        self.addCleanup(window.deleteLater)
        self.addCleanup(window.hide)
        window.show()
        qt.processEvents()
        window.resize(window.minimumSize())
        qt.processEvents()
        note = next(label for label in window.findChildren(QtWidgets.QLabel)
                    if label.text().startswith("Each panel opens"))
        self.assertGreaterEqual(note.height(), note.heightForWidth(note.width()))
