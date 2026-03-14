# payment.py

class Payment:

    def __init__(self, paymentId, amount, method="Online"):
        self.paymentId = paymentId
        self.amount = amount
        self.method = method
        self.status = "Pending"

    def processPayment(self):
        self.status = "Completed"
        print("Payment processed successfully")

    def refundPayment(self):
        self.status = "Refunded"
        print("Payment refunded")

    def viewPaymentStatus(self):
        print("Payment ID:", self.paymentId)
        print("Amount:", self.amount)
        print("Method:", self.method)
        print("Status:", self.status)