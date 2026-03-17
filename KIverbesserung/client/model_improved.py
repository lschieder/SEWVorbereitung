import requests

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
