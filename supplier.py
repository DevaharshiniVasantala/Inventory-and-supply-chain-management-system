class Supplier:
    def __init__(self, supplier_id, name, contact):
        self.supplier_id = supplier_id
        self.name = name
        self.contact = contact

    def addSupplier(self):
        print(f"Supplier {self.name} added successfully.")

    def updateSupplier(self, new_name, new_contact):
        self.name = new_name
        self.contact = new_contact
        print("Supplier details updated.")

    def deleteSupplier(self):
        print(f"Supplier {self.name} deleted from system.")

    def displaySupplier(self):
        print("Supplier ID:", self.supplier_id)
        print("Name:", self.name)
        print("Contact:", self.contact)