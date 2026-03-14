# report.py

class Report:

    def __init__(self, reportId, reportType, date):
        self.reportId = reportId
        self.reportType = reportType
        self.date = date

    def generateReport(self):
        print("Generating", self.reportType, "report for", self.date)

    def viewReport(self):
        print("Report ID:", self.reportId)
        print("Report Type:", self.reportType)
        print("Date:", self.date)