# inventory.py

class Inventory:

    def __init__(self, inventoryId):
        self.inventoryId = inventoryId
        self.stockLevel = {}

    def addStock(self, product, quantity):

        if product.productId in self.stockLevel:
            self.stockLevel[product.productId] += quantity
        else:
            self.stockLevel[product.productId] = quantity

        print("Stock added for product:", product.name)

    def removeStock(self, product, quantity):

        if product.productId in self.stockLevel:

            if self.stockLevel[product.productId] >= quantity:
                self.stockLevel[product.productId] -= quantity
                print("Stock removed for product:", product.name)
            else:
                print("Not enough stock available")

        else:
            print("Product not found in inventory")

    def checkStock(self, product):

        return self.stockLevel.get(product.productId, 0)