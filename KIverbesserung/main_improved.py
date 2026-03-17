import sys

from PyQt6.QtWidgets import QApplication

from client.controller_improved import Controller
from client.model_improved import Model
from client.view_improved import View


if __name__ == "__main__":
    app = QApplication(sys.argv)
    model = Model()
    view = View()
    controller = Controller(view, model)
    view.show()
    sys.exit(app.exec())
