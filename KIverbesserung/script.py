
# Write all improved files and README

model_py = '''import requests

BASE_URL = "http://127.0.0.1:5000"


class Model:
    """Handles all HTTP communication with the Flask REST backend."""

    def _get(self, url: str) -> str:
        response = requests.get(url)
        response.raise_for_status()
        return response.text

    def _post(self, url: str) -> str:
        response = requests.post(url)
        response.raise_for_status()
        return response.text

    def _put(self, url: str) -> str:
        response = requests.put(url)
        response.raise_for_status()
        return response.text

    def _delete(self, url: str) -> str:
        response = requests.delete(url)
        response.raise_for_status()
        return response.text

    def get_all(self) -> str:
        return self._get(f"{BASE_URL}/")

    def get_by_name(self, name: str) -> str:
        return self._get(f"{BASE_URL}/items/{name}")

    def add_item(self, name: str, price: int, amount: int) -> str:
        return self._post(f"{BASE_URL}/items/{name}/{price}/{amount}")

    def update_item(self, name: str, price: int, amount: int) -> str:
        return self._put(f"{BASE_URL}/items/{name}/{price}/{amount}")

    def remove_item(self, name: str) -> str:
        return self._delete(f"{BASE_URL}/items/{name}")
'''

view_py = '''import os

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
'''

controller_py = '''from client.model import Model
from client.view import View


class Controller:
    """Connects View and Model; handles user interactions."""

    def __init__(self, view: View, model: Model):
        self.view = view
        self.model = model
        self.view.Startbutton.clicked.connect(self.run)

    def run(self):
        method = self.view.get_method()
        name = self.view.get_name()
        price = self.view.get_price()
        amount = self.view.get_amount()

        try:
            data = self._dispatch(method, name, price, amount)
            self.view.set_output(str(data))
        except Exception as e:
            self.view.set_output(f"Fehler: {e}")

    def _dispatch(self, method: str, name: str, price: int, amount: int) -> str:
        match method:
            case "GET":
                return self.model.get_all() if not name else self.model.get_by_name(name)
            case "POST":
                return self.model.add_item(name, price, amount)
            case "PUT":
                return self.model.update_item(name, price, amount)
            case "DELETE":
                return self.model.remove_item(name)
            case _:
                raise ValueError(f"Unbekannte Methode: {method}")
'''

main_py = '''import sys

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
'''

item_py = '''class Item:
    """Represents a single inventory item."""

    def __init__(self, name: str, price: float, amount: int):
        self.name = name
        self.price = price
        self.amount = amount

    def __str__(self) -> str:
        return f"{self.name}: {self.price}€, {self.amount} Stück"

    def to_string(self) -> str:
        return str(self)
'''

app_py = '''from flask import Flask, jsonify, make_response
from http import HTTPStatus

from server.item import Item

app = Flask(__name__)
items: list[Item] = []


@app.get("/")
def get_all():
    content = "Inhalt:\\n" + "\\n".join(str(i) for i in items)
    return content, HTTPStatus.OK


@app.get("/items/<name>")
def get_by_name(name: str):
    item = next((i for i in items if i.name == name), None)
    if item:
        return str(item), HTTPStatus.OK
    return make_response(jsonify("Dieser Name ist nicht auf der Liste oder ungültig!")), HTTPStatus.BAD_REQUEST


@app.post("/items/<name>/<int:price>/<int:amount>")
def add_item(name: str, price: int, amount: int):
    if any(i.name == name for i in items):
        return make_response(jsonify("Item existiert bereits! PUT verwenden.")), HTTPStatus.ALREADY_REPORTED
    if price > 0 and amount > 0:
        items.append(Item(name, price, amount))
        return make_response(jsonify("Item korrekt hinzugefügt!")), HTTPStatus.CREATED
    return make_response(jsonify("Preis und Menge müssen > 0 sein!")), HTTPStatus.BAD_REQUEST


@app.put("/items/<name>/<int:price>/<int:amount>")
def put_item(name: str, price: int, amount: int):
    for i, existing in enumerate(items):
        if existing.name == name:
            items[i] = Item(name, price, amount)
            return make_response(jsonify("Item wurde korrekt aktualisiert.")), HTTPStatus.OK
    return make_response(jsonify(f"{name} ist nicht auf der Liste. Bitte zuerst hinzufügen.")), HTTPStatus.BAD_REQUEST


@app.delete("/items/<name>")
def delete_item(name: str):
    for i, existing in enumerate(items):
        if existing.name == name:
            items.pop(i)
            return make_response(jsonify("Item korrekt gelöscht.")), HTTPStatus.OK
    return make_response(jsonify(f"Item '{name}' ist nicht auf der Liste!")), HTTPStatus.BAD_REQUEST


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
'''

readme = '''# Inventory Manager – PyQt6 + Flask REST App

Eine einfache Desktop-Anwendung zur Verwaltung eines Lagerbestands.  
Das Frontend ist in **PyQt6** (MVC-Muster) implementiert, das Backend ist ein **Flask REST-Server**.

---

## Projektstruktur

```
project/
├── main.py            # Einstiegspunkt – startet die PyQt6-App
├── client/
│   ├── view.py        # GUI-Logik (PyQt6 MainWindow)
│   ├── model.py       # HTTP-Kommunikation mit dem Server
│   ├── controller.py  # Verbindet View und Model
│   └── gui.ui         # Qt Designer UI-Datei
└── server/
    ├── app.py         # Flask REST-Server
    └── item.py        # Item-Datenklasse
```

---

## Architektur (MVC)

| Schicht       | Datei              | Aufgabe                                      |
|---------------|--------------------|----------------------------------------------|
| **View**      | `client/view.py`   | Zeigt UI an, liest Eingaben                  |
| **Model**     | `client/model.py`  | Sendet HTTP-Requests an den Flask-Server     |
| **Controller**| `client/controller.py` | Reagiert auf Button-Klick, koordiniert View & Model |
| **Server**    | `server/app.py`    | Flask REST-API, verwaltet Items im Speicher  |
| **Item**      | `server/item.py`   | Datenklasse für ein Lagerobjekt              |

---

## REST-Endpunkte

| Methode  | URL                              | Beschreibung                        |
|----------|----------------------------------|-------------------------------------|
| `GET`    | `/`                              | Alle Items abrufen                  |
| `GET`    | `/items/<name>`                  | Item nach Name suchen               |
| `POST`   | `/items/<name>/<price>/<amount>` | Neues Item hinzufügen               |
| `PUT`    | `/items/<name>/<price>/<amount>` | Bestehendes Item aktualisieren      |
| `DELETE` | `/items/<name>`                  | Item löschen                        |

---

## Voraussetzungen

```bash
pip install flask pyqt6 requests
```

---

## Starten

**1. Server starten:**
```bash
python server/app.py
```

**2. Client starten:**
```bash
python main.py
```

---

## Bedienung

1. Methode (GET / POST / PUT / DELETE) im Dropdown auswählen
2. Name, Preis und Menge eingeben (bei GET nur Name nötig)
3. Auf **Start** klicken
4. Ergebnis erscheint im Ausgabefeld

---

## Verbesserungen gegenüber Original

- `item` → `Item` (PEP 8 Klassenname)
- `model.py`: interne `_get/_post/_put/_delete` Hilfsmethoden, keine doppelte Logik
- `controller.py`: `match/case` statt verschachteltem `if/elif`, eigene `_dispatch`-Methode
- `view.py`: doppelte `show_status`-Methode entfernt
- `app.py`: `next()` statt `for`-Loop für Suche, `items.pop(i)` statt `items.remove()`
- Typ-Annotationen in allen Methoden
- `__str__` in `Item` statt nur `to_string()`
'''

files = {
    "model_improved.py": model_py,
    "view_improved.py": view_py,
    "controller_improved.py": controller_py,
    "main_improved.py": main_py,
    "item_improved.py": item_py,
    "app_improved.py": app_py,
    "README.md": readme,
}

for fname, content in files.items():
    with open(fname, "w", encoding="utf-8") as f:
        f.write(content)

print("All files written.")
