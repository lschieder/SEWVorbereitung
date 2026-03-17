from client.model import Model
from client.view import View


class Controller:
    def __init__(self, view: View, model: Model):
        self.view = view
        self.model = model
        self.view.Startbutton.clicked.connect(self.run)


    def run(self):
        method = self.view.get_method()
        print(method)
        name = self.view.get_name()
        price = int(self.view.get_price())
        amount = int(self.view.get_amount())

        try:
            if method == "GET":
                if not name:
                    data = self.model.getAll()
                else:
                    data = self.model.getByName(name)

            elif method == "POST":
                print("hohoho")
                data = self.model.add_item(name, price, amount)



            elif method == "PUT":
                data = self.model.updateItem(name,price,amount)


            elif method == "DELETE":
                data = self.model.remove_item(name)

            self.view.set_output(str(data))
        except Exception as e:
            self.view.set_output(f"Fehler: {e}")