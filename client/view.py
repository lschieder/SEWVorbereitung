import os

from PyQt6.QtWidgets import QMainWindow
from PyQt6 import uic

class View(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(os.path.join(os.path.dirname(__file__), "gui.ui"), self)
        #uic.loadUi("gui.ui",self)

    def set_output(self, text):
        self.output.setPlainText(text)

    def get_name(self):
        return self.name.text()

    def get_price(self):
        return int(self.price.text()) if self.price.text() else 0

    def get_amount(self):
        return int(self.amount.text()) if self.amount.text() else 0

    def show_status(self, message):
        self.statusbar.showMessage(message)

    def get_method(self):
        return self.Befehl.currentText()

    def reset(self):
        self.name.clear()
        self.price.clear()
        self.amount.clear()
        self.output.clear()

    def show_status(self, message, duration=10000):  # 5s anzeigen
        self.statusbar.showMessage(message, duration)