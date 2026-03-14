# product.py

class Product:

    def __init__(self, productId, name, price, quantity):
        self.productId = productId
        self.name = name
        self.price = price
        self.quantity = quantity

    def updateDetails(self, name=None, price=None, quantity=None):

        if name:
            self.name = name

        if price:
            self.price = price

        if quantity is not None:
            self.quantity = quantity

        print("Product details updated")

    def displayProduct(self):
        print("Product ID:", self.productId)
        print("Name:", self.name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)