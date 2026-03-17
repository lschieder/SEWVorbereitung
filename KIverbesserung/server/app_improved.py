from flask import Flask, jsonify, make_response
from http import HTTPStatus

from item_improved import Item

app = Flask(__name__)
items: list[Item] = []


@app.get("/")
def get_all():
    content = "Inhalt:\n" + "\n".join(str(i) for i in items)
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
