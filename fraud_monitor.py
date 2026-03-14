class FraudMonitor:

    def detectOrderFraud(self, order_amount):
        if order_amount > 50000:
            print("⚠ Suspicious Order: High order value detected!")
            return True
        else:
            print("Order looks normal.")
            return False

    def detectPaymentFraud(self, payment_attempts):
        if payment_attempts > 3:
            print("⚠ Payment Fraud Risk: Too many failed attempts.")
            return True
        else:
            print("Payment activity normal.")
            return False

    def detectSupplierFraud(self, price, market_price):
        if price > market_price * 1.5:
            print("⚠ Supplier Fraud: Price much higher than market.")
            return True
        else:
            print("Supplier price seems valid.")
            return False

    def sendAlert(self, message):
        print("🚨 FRAUD ALERT:", message)