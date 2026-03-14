# order.py

from datetime import datetime

class Order:

    def __init__(self, orderId):

        self.orderId = orderId
        self.date = datetime.now()
        self.status = "Created"

        # links to other modules
        self.payment = None
        self.returnRequest = None
        self.report = None

    def createOrder(self):

        self.status = "Order Placed"
        print("Order created with ID:", self.orderId)

    def cancelOrder(self):

        self.status = "Cancelled"
        print("Order cancelled")

    def trackOrder(self):

        print("Order ID:", self.orderId)
        print("Order Date:", self.date)
        print("Order Status:", self.status)

    # linking Payment module
    def attachPayment(self, payment):

        self.payment = payment
        print("Payment linked with order")

    # linking Return module
    def attachReturn(self, returnRequest):

        self.returnRequest = returnRequest
        print("Return request linked with order")

    # linking Report module
    def attachReport(self, report):

        self.report = report
        print("Report linked with order")