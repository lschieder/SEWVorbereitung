import sys
from PyQt6.QtWidgets import QApplication

from client.controller import Controller
from client.model import Model
from client.view import View

if __name__ == "__main__":
    app = QApplication(sys.argv)
    model = Model()
    view = View()
    controller = Controller(view, model)
    view.show()
    sys.exit(app.exec())