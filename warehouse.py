# warehouse.py

class Warehouse:

    def __init__(self, warehouseId, location):

        self.warehouseId = warehouseId
        self.location = location

    def updateStock(self, inventory, product, quantity):

        inventory.addStock(product, quantity)
        print("Warehouse updated stock")

    def dispatchOrder(self, inventory, product, quantity):

        inventory.removeStock(product, quantity)
        print("Order dispatched from warehouse")

    def receiveStock(self, inventory, product, quantity):

        inventory.addStock(product, quantity)
        print("Stock received in warehouse")