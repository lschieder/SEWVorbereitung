from http import HTTPStatus

import requests

BASE_URL = "http://127.0.0.1:5000"
class Model:

    def getAll(self):
        response = requests.get(f"{BASE_URL}/")
        response.raise_for_status()
        return response.text

    def getByName(self, name):
        response = requests.get(f"{BASE_URL}/items/{name}")
        response.raise_for_status()
        return response.text

    def updateItem(self,name, price, amount):
        response = requests.put(f"{BASE_URL}/items/{name}/{price}/{amount}")
        response.raise_for_status()
        return response.text

    def add_item(self,name,price,amount):
        response = requests.post(f"{BASE_URL}/items/{name}/{price}/{amount}")
        response.raise_for_status()
        return response.text

    def remove_item(self,name):
        response = requests.delete(f"{BASE_URL}/items/{name}")
        response.raise_for_status()
        return response.text
