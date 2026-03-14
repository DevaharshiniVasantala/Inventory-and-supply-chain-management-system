# user.py

from order import Order
from return_module import Return


class User:

    def __init__(self, userId, name, email, role):
        self.userId = userId
        self.name = name
        self.email = email
        self.role = role

    def login(self):
        print(f"User {self.name} logged in successfully.")

    def placeOrder(self, orderId, date):
        print(f"{self.name} is placing an order.")
        order = Order(orderId, date)
        order.createOrder()
        return order

    def requestReturn(self, order, reason):
        print(f"{self.name} requested return for order {order.orderId}")
        return_obj = Return(order.orderId, reason)
        return_obj.requestReturn()
        return return_obj

    def viewStatus(self, order):
        print(f"{self.name} is checking order status:")
        order.trackOrder()