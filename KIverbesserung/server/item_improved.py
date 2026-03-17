class Item:
    """Represents a single inventory item."""

    def __init__(self, name: str, price: float, amount: int):
        self.name = name
        self.price = price
        self.amount = amount

    def __str__(self) -> str:
        return f"{self.name}: {self.price}€, {self.amount} Stück"

    def to_string(self) -> str:
        return str(self)
