class item:
    def __init__(self, name, price, amount):
        self.name = name
        self.price = price
        self.amount = amount

    def to_string(self):
        return f"{self.name}: {self.price}€, {self.amount} Stück"
