Hier ist die überarbeitete Aufgabenstellung mit einer Einkaufsliste:

***

# 📋 Aufgabenstellung: Einkaufsliste mit REST API & Qt GUI

## Projektübersicht

Entwickle eine vollständige Einkaufslisten-Anwendung in **Python**, die nach dem **MVC-Muster** strukturiert ist. Die Anwendung besteht aus einem REST-API-Server (Backend) und einem Qt-GUI-Client (Frontend).

***

## Technische Anforderungen

### Technologien
- **Sprache:** Python 3.x
- **GUI:** PyQt6 mit Qt Designer (`.ui`-Datei)
- **REST-Server:** `Flask` oder `FastAPI`
- **HTTP-Client:** `requests`-Library
- **Architektur:** MVC (Model – View – Controller)

***

## Projektstruktur

```
shopping_list/
├── server/
│   └── app.py              # REST API Server
├── client/
│   ├── main.py             # Einstiegspunkt
│   ├── model.py            # Model: HTTP-Requests an die API
│   ├── view.py             # View: GUI-Logik (lädt .ui-Datei)
│   ├── controller.py       # Controller: Verbindet Model & View
│   └── shopping.ui         # Qt Designer UI-Datei
└── requirements.txt
```

***

## Teil 1 – REST API Server

Implementiere einen Server mit folgenden **Endpunkten**. Alle Endpunkte empfangen und geben JSON zurück. Die Daten werden **im Speicher** (z. B. eine Python-Liste oder ein Dictionary) gehalten – keine Datenbank nötig.

| HTTP-Methode | Endpunkt | Beschreibung |
|---|---|---|
| `GET` | `/items` | Alle Einträge abrufen |
| `POST` | `/items` | Neuen Eintrag hinzufügen |
| `PUT` | `/items/<id>` | Eintrag aktualisieren (Name oder Menge) |
| `DELETE` | `/items/<id>` | Eintrag löschen |

**Ein Eintrag (Item) hat folgende Felder:**
```json
{ "id": 1, "name": "Milch", "quantity": 2 }
```

**Fehlerbehandlung:**
- Eintrag nicht gefunden → HTTP `404` mit Fehlermeldung
- Fehlende Pflichtfelder im Body → HTTP `400`

***

## Teil 2 – Qt GUI Client (MVC)

### View (`view.py` + `shopping.ui`)
Entwerfe die GUI im **Qt Designer** mit:
- Einem **Eingabefeld** für den Artikelnamen
- Einem **Eingabefeld** für die Menge
- Buttons: `Hinzufügen`, `Aktualisieren`, `Löschen`, `Alle laden`
- Einer **Liste/Tabelle** zur Anzeige aller Einträge
- Einem **Statuslabel** für Erfolgs- und Fehlermeldungen

### Model (`model.py`)
- Kapselt alle **HTTP-Requests** an den Server
- Enthält Methoden: `get_all()`, `add(name, quantity)`, `update(id, name, quantity)`, `delete(id)`
- Gibt bei Fehler (HTTP 4xx) eine Exception oder Fehlerwert zurück
- Kennt **keine** GUI-Komponenten

### Controller (`controller.py`)
- Verbindet View und Model
- Reagiert auf Button-Klicks (Qt-Signale)
- Ruft die entsprechende Model-Methode auf
- Übergibt Ergebnisse oder Fehlermeldungen zurück an die View

***

## Bewertungskriterien

| Kriterium | Gewichtung |
|---|---|
| Korrekte MVC-Trennung | ★★★★☆ |
| Alle 4 REST-Methoden korrekt implementiert | ★★★★☆ |
| Qt Designer UI (`.ui`-Datei verwendet) | ★★★☆☆ |
| Fehlerbehandlung (404, 400, Verbindungsfehler) | ★★★☆☆ |
| Code-Qualität & Struktur | ★★★☆☆ |

***

## Hinweise & Tipps

- Starte zuerst den **Server**, dann den **Client**
- Um einen Eintrag zu aktualisieren oder zu löschen, muss er zuerst in der Liste **ausgewählt** werden – die ID wird dabei automatisch übernommen
- Teste die Endpunkte vorab mit `curl` oder Postman
- Der Server läuft standardmäßig auf `http://localhost:5000`
- **Model** kennt keine View, **View** kennt kein Model – nur der **Controller** kommuniziert mit beiden

***

Wenn du fertig bist, schick mir deinen Code und ich bewerte ihn mit detailliertem Feedback! 🚀