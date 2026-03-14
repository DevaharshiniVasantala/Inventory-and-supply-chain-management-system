from ui import start_ui

from product import Product
from inventory import Inventory
from order import Order
from warehouse import Warehouse
from user import User
from manager import Manager
from admin import Admin
from fraud_monitor import FraudMonitor
from payment import Payment
from report import Report

# System objects
inventory = Inventory("INV1")
warehouse = Warehouse("WH1", "Hyderabad")

system_user = User("U1", "SystemUser", "mail", "User")
system_manager = Manager("M1", "Manager")
system_admin = Admin("A1", "Admin")

fraud_monitor = FraudMonitor()

# Dynamic storage
products = {}
orders = {}
payments = {}


# USER FUNCTIONS


def place_order(order_id):

    order = Order(order_id)
    order.createOrder()

    orders[order_id] = order

    print("Order placed successfully")


def track_order(order_id):

    if order_id in orders:
        orders[order_id].trackOrder()
    else:
        print("Order not found")


def request_return(order_id, reason):

    if order_id in orders:

        return_obj = system_user.requestReturn(orders[order_id], reason)
        orders[order_id].attachReturn(return_obj)

    else:
        print("Order not found")


def view_status(order_id):

    if order_id in orders:
        system_user.viewStatus(orders[order_id])
    else:
        print("Order not found")



# MANAGER FUNCTIONS

def approve_order(order_id):

    if order_id in orders:
        system_manager.approveOrder(orders[order_id])
    else:
        print("Order not found")


def reject_order(order_id):

    if order_id in orders:
        system_manager.rejectOrder(orders[order_id])
    else:
        print("Order not found")


def check_inventory(product_id):

    if product_id in products:

        stock = inventory.checkStock(products[product_id])
        print("Stock level:", stock)

    else:
        print("Product not found")


def view_reports(report_id, report_type, date):

    system_manager.viewReports(report_id, report_type, date)



# ADMIN FUNCTIONS

def manage_users():

    system_admin.manageUsers()


def manage_suppliers():

    system_admin.manageSuppliers()


def monitor_fraud(order_amount):

    fraud_monitor.detectOrderFraud(order_amount)


def generate_reports():

    report = Report("R1", "System", "2025")
    report.generateReport()


def process_refund(payment_id, amount):

    payment = Payment(payment_id, amount)

    payments[payment_id] = payment

    payment.refundPayment()



# WAREHOUSE FUNCTIONS


def receive_stock(product_id, name, price, qty):

    if product_id not in products:

        products[product_id] = Product(product_id, name, price, qty)

    warehouse.receiveStock(inventory, products[product_id], qty)


def dispatch_order(product_id, qty):

    if product_id in products:

        warehouse.dispatchOrder(inventory, products[product_id], qty)

    else:
        print("Product not found")


def add_stock(product_id, name, price, qty):

    if product_id not in products:

        products[product_id] = Product(product_id, name, price, qty)

    inventory.addStock(products[product_id], qty)

    print(f"{qty} units of {name} added to inventory")


def check_stock_wh(product_id):

    if product_id in products:

        stock = inventory.checkStock(products[product_id])

        print("Stock level:", stock)

    else:
        print("Product not found")


# START UI


start_ui(
    place_order,
    track_order,
    request_return,
    view_status,
    approve_order,
    reject_order,
    check_inventory,
    view_reports,
    manage_users,
    manage_suppliers,
    monitor_fraud,
    generate_reports,
    process_refund,
    receive_stock,
    dispatch_order,
    add_stock,
    check_stock_wh
)