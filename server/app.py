from flask import Flask, jsonify, make_response, request
from http import HTTPStatus

from server.item import item

app = Flask(__name__)

items = []


@app.get("/")
def get_all():
    str = "Inhalt: \n"
    for i in items:
        str += i.to_string() + "\n"
    return str, HTTPStatus.OK

@app.get("/items/<string:name>")
def get_by_name(name):
    """
    Rest Endpoint um einen Eintrag über den Namen zubekommen
    :param name: übernimmt den Namen
    :return: Ob der Name gefunden wurde oder nicht HTTPSstatus
    """
    for i in range(len(items)):
        if items[i].name == name:
            return items[i].to_string(), HTTPStatus.OK

    return make_response(jsonify("dieser name ist entweder nicht auf der Liste oder ungültig!")), HTTPStatus.BAD_REQUEST



@app.post("/items/<string:name>/<int:price>/<int:amount>")
def add_item(name, price, amount):
    print(f"POST erhalten: {name}, {price}, {amount}")  # Debug
    if any(i.name == name for i in items):  # Fix: any() statt __contains__
        return make_response(jsonify("Item existiert! PUT verwenden."), HTTPStatus.ALREADY_REPORTED)
    if price > 0 and amount > 0:  # & → and
        items.append(item(name, price, amount))
        print(f"Item '{name}' hinzugefügt")
        return make_response(jsonify("Item korrekt hinzugefügt!"), HTTPStatus.CREATED)
    return make_response(jsonify("Preis/Menge >0 !"), HTTPStatus.BAD_REQUEST)


@app.put("/items/<string:name>/<int:price>/<int:amount>")
def put_item(name, price, amount):
    for i in range(len(items)):
        if items[i].name == name:
            items[i] = item(name,price,amount)
            return make_response(jsonify("Item Wurde korrekt hinzugefügt")), HTTPStatus.OK
    return make_response(jsonify(f"{name} ist nicht auf der Liste. Um es zu aktualisieren fügen sie es erst hinzu.")), HTTPStatus.BAD_REQUEST

@app.delete("/items/<string:name>")
def delete_item(name):
    for i in range(len(items)):
        if items[i].name == name:
            items.remove(items[i])
            return make_response(jsonify("Korrekt gelöscht")), HTTPStatus.OK

    return make_response(jsonify(f"Item {name} ist nicht auf der Liste!")), HTTPStatus.BAD_REQUEST



if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)




