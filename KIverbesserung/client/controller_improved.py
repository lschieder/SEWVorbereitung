from client.model import Model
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
