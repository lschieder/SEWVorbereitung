import os

from PyQt6.QtWidgets import QMainWindow
from PyQt6 import uic


class View(QMainWindow):
    """PyQt6 main window, loaded from gui.ui."""

    def __init__(self):
        super().__init__()
        uic.loadUi(os.path.join(os.path.dirname(__file__), "gui.ui"), self)

    def set_output(self, text: str):
        self.output.setPlainText(text)

    def get_name(self) -> str:
        return self.name.text()

    def get_price(self) -> int:
        return int(self.price.text()) if self.price.text() else 0

    def get_amount(self) -> int:
        return int(self.amount.text()) if self.amount.text() else 0

    def get_method(self) -> str:
        return self.Befehl.currentText()

    def show_status(self, message: str, duration: int = 10000):
        self.statusbar.showMessage(message, duration)

    def reset(self):
        self.name.clear()
        self.price.clear()
        self.amount.clear()
        self.output.clear()
