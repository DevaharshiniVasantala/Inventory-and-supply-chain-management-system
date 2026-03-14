# manager.py

from report import Report


class Manager:

    def __init__(self, managerId, name):
        self.managerId = managerId
        self.name = name

    def approveOrder(self, order):
        order.status = "Approved"
        print(f"Manager {self.name} approved Order {order.orderId}")

    def rejectOrder(self, order):
        order.status = "Rejected"
        print(f"Manager {self.name} rejected Order {order.orderId}")

    def viewReports(self, reportId, reportType, date):
        report = Report(reportId, reportType, date)
        report.generateReport()