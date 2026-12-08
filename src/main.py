
import sys
from pathlib import Path

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout
)

from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt


# Find the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Find our character image
CHARACTER_PATH = (
    PROJECT_ROOT
    / "assets"
    / "characters"
    / "chibi"
    / "neutral.png"
)


class ChibiWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("My Chibi Companion")
        self.resize(420, 520)

        # Create the layout
        layout = QVBoxLayout()

        # Create an image label
        self.character = QLabel()

        # Load our character image
        pixmap = QPixmap(str(CHARACTER_PATH))

        # Check whether the image loaded
        if pixmap.isNull():
            self.character.setText(
                "Character image not found!"
            )
        else:
            # Resize image while preserving proportions
            pixmap = pixmap.scaled(
                360,
                360,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

            self.character.setPixmap(pixmap)

        # Center the character
        self.character.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Add character to layout
        layout.addWidget(self.character)

        # Create greeting
        greeting = QLabel(
            "Hello! How can I help you today? ✨"
        )

        greeting.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(greeting)

        # Apply layout to window
        self.setLayout(layout)


app = QApplication(sys.argv)

window = ChibiWidget()
window.show()

sys.exit(app.exec())

