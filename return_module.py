# return_module.py

class Return:

    def __init__(self, returnId, reason):
        self.returnId = returnId
        self.reason = reason
        self.status = "Requested"

    def requestReturn(self):
        print("Return requested for Order:", self.returnId)
        print("Reason:", self.reason)

    def approveReturn(self):
        self.status = "Approved"
        print("Return approved")

    def rejectReturn(self):
        self.status = "Rejected"
        print("Return rejected")

    def trackReturn(self):
        print("Return ID:", self.returnId)
        print("Reason:", self.reason)
        print("Status:", self.status)