# Inventory Manager – PyQt6 + Flask REST App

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
