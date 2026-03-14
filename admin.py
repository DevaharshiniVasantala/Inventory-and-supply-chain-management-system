from supplier import Supplier
from fraud_monitor import FraudMonitor

class Admin:

    def __init__(self, admin_id, name):
        self.admin_id = admin_id
        self.name = name
        self.suppliers = []
        self.fraud_monitor = FraudMonitor()

    def manageUsers(self):
        print("Admin managing users...")

    def manageSuppliers(self):
        print("Admin managing suppliers...")

    def addSupplier(self, supplier):
        self.suppliers.append(supplier)
        print("Supplier added to system.")

    def removeSupplier(self, supplier_id):
        for s in self.suppliers:
            if s.supplier_id == supplier_id:
                self.suppliers.remove(s)
                print("Supplier removed.")
                return
        print("Supplier not found.")

    def monitorFraud(self):
        print("Admin checking fraud reports...")

    def generateReports(self):
        print("Generating system report...")