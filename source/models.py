class Product:
    def __init__(self, id: int, name: str, price: float, quantity: int):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity

    @classmethod
    def from_row(cls, row: tuple) -> "Product":
        return cls(row[0], row[1], row[2], row[3])

    def __repr__(self) -> str:
        return f"Product(id={self.id}, name={self.name!r}, price={self.price}, quantity={self.quantity})"


class Courier:
    def __init__(self, id: int, name: str, phone: str):
        self.id = id
        self.name = name
        self.phone = phone

    @classmethod
    def from_row(cls, row: tuple) -> "Courier":
        return cls(row[0], row[1], row[2])

    def __repr__(self) -> str:
        return f"Courier(id={self.id}, name={self.name!r}, phone={self.phone!r})"


class OrderItem:
    def __init__(self, product_id: int, quantity: int):
        self.product_id = product_id
        self.quantity = quantity


class Order:
    def __init__(
        self,
        id: int,
        customer_name: str,
        customer_address: str,
        customer_phone: str,
        courier: str,
        status: str,
        products: list,
    ):
        self.id = id
        self.customer_name = customer_name
        self.customer_address = customer_address
        self.customer_phone = customer_phone
        self.courier = courier
        self.status = status
        self.products = products
