"""
E-Commerce System - Main Application
Demonstrates product management, customer management, order processing, payments, and notifications.
"""

from products.product import Product
from products.product_manager import ProductManager
from products.inventory import Inventory

from customers.customer import Customer
from customers.customer_manager import CustomerManager

from orders.order import Order
from orders.order_manager import OrderManager

from payments.upi import UPIPayment
from payments.card import CardPayment
from payments.cash import CashPayment

from notifications.email import EmailNotification
from notifications.sms import SMSNotification
from notifications.whatsapp import WhatsAppNotification

from reports.report_manager import ReportManager


def main():
    print("=" * 60)
    print("WELCOME TO E-COMMERCE SYSTEM")
    print("=" * 60)
    print()
    
    # Initialize managers
    product_manager = ProductManager()
    customer_manager = CustomerManager()
    order_manager = OrderManager()
    inventory = Inventory()
    report_manager = ReportManager()
    
    # ==================== PRODUCT MANAGEMENT ====================
    print("1. PRODUCT MANAGEMENT")
    print("-" * 60)
    
    # Add a new product
    new_product = Product("P007", "USB Hub", 39.99, "Electronics", 25)
    product_manager.add_product(new_product)
    
    # List all products
    print("\nAll Products:")
    for product in product_manager.list_all_products():
        print(f"  {product}")
    
    # Search by category
    print("\nElectronics Products:")
    for product in product_manager.search_by_category("Electronics"):
        print(f"  {product}")
    
    print()
    
    # ==================== CUSTOMER MANAGEMENT ====================
    print("2. CUSTOMER MANAGEMENT")
    print("-" * 60)
    
    # Add a new customer
    new_customer = Customer("C004", "Alice Williams", "alice@example.com", "+1-111-222-3333", "321 Elm St, City, State")
    customer_manager.add_customer(new_customer)
    
    # List all customers
    print("\nAll Customers:")
    for customer in customer_manager.list_all_customers():
        print(f"  {customer}")
    
    print()
    
    # ==================== ORDER MANAGEMENT ====================
    print("3. ORDER MANAGEMENT")
    print("-" * 60)
    
    # Create a new order
    items = [
        {"product_id": "P002", "quantity": 3, "price": 25.99},
        {"product_id": "P006", "quantity": 1, "price": 49.99}
    ]
    total = (3 * 25.99) + 49.99
    new_order = Order("O004", "C004", items, total)
    order_manager.create_order(new_order)
    
    # Update order status
    order_manager.update_order_status("O004", "processing")
    
    # List all orders
    print("\nAll Orders:")
    for order in order_manager.list_all_orders():
        print(f"  {order}")
    
    print()
    
    # ==================== INVENTORY MANAGEMENT ====================
    print("4. INVENTORY MANAGEMENT")
    print("-" * 60)
    
    # Check stock
    stock = inventory.check_stock("P001")
    print(f"\nStock for P001: {stock} units")
    
    # Decrease stock after purchase
    inventory.decrease_stock("P002", 3)
    
    # Get inventory value
    value = inventory.get_inventory_value()
    print(f"\nTotal Inventory Value: ${value:.2f}")
    
    # Low stock alert
    low_stock = inventory.get_low_stock_alert(15)
    if low_stock:
        print(f"\nLow Stock Items:")
        for product in low_stock:
            print(f"  {product.name}: {product.stock} units")
    
    print()
    
    # ==================== PAYMENT PROCESSING ====================
    print("5. PAYMENT PROCESSING")
    print("-" * 60)
    
    # UPI Payment
    print("\nProcessing UPI Payment:")
    upi_payment = UPIPayment(131.97, "O004", "alice@upi")
    upi_payment.process_payment()
    upi_payment.verify_payment()
    
    # Card Payment
    print("\nProcessing Card Payment:")
    card_payment = CardPayment(999.99, "O005", "1234567890123456", "123", "12/25")
    card_payment.process_payment()
    card_payment.verify_payment()
    
    # Cash Payment
    print("\nProcessing Cash Payment:")
    cash_payment = CashPayment(49.99, "O003")
    cash_payment.process_payment(50.00)
    cash_payment.verify_payment()
    
    print()
    
    # ==================== NOTIFICATIONS ====================
    print("6. NOTIFICATIONS")
    print("-" * 60)
    
    # Email Notification
    print("\nSending Email Notification:")
    email = EmailNotification("alice@example.com", "Order Confirmation", "Your order O004 has been confirmed!")
    email.send()
    
    # SMS Notification
    print("\nSending SMS Notification:")
    sms = SMSNotification("+1-111-222-3333", "Your order has been shipped!")
    sms.send()
    
    # WhatsApp Notification
    print("\nSending WhatsApp Notification:")
    whatsapp = WhatsAppNotification("+1-111-222-3333", "Thank you for your purchase! Track your order at our website.")
    whatsapp.send()
    
    print()
    
    # ==================== REPORTS ====================
    print("7. REPORTS")
    print("-" * 60)
    print()
    
    report_manager.generate_all_reports()


def demo_menu():
    """Interactive menu for e-commerce system"""
    while True:
        print("\n" + "=" * 60)
        print("E-COMMERCE SYSTEM MENU")
        print("=" * 60)
        print("1. Run Full Demo")
        print("2. Product Management")
        print("3. Customer Management")
        print("4. Order Management")
        print("5. Payment Processing")
        print("6. Notifications")
        print("7. Generate Reports")
        print("0. Exit")
        print("-" * 60)
        
        choice = input("Enter your choice (0-7): ").strip()
        
        if choice == "1":
            main()
        elif choice == "2":
            product_demo()
        elif choice == "3":
            customer_demo()
        elif choice == "4":
            order_demo()
        elif choice == "5":
            payment_demo()
        elif choice == "6":
            notification_demo()
        elif choice == "7":
            report_demo()
        elif choice == "0":
            print("Thank you for using E-Commerce System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def product_demo():
    """Product management demo"""
    print("\n" + "=" * 60)
    print("PRODUCT MANAGEMENT DEMO")
    print("=" * 60)
    
    pm = ProductManager()
    
    while True:
        print("\n1. Add Product")
        print("2. List All Products")
        print("3. Search by Category")
        print("4. Low Stock Alert")
        print("0. Back")
        
        choice = input("Enter choice: ").strip()
        
        if choice == "1":
            pid = input("Product ID: ").strip()
            name = input("Product Name: ").strip()
            price = float(input("Price: "))
            category = input("Category: ").strip()
            stock = int(input("Stock: "))
            product = Product(pid, name, price, category, stock)
            pm.add_product(product)
        
        elif choice == "2":
            print("\nAll Products:")
            for p in pm.list_all_products():
                print(f"  {p}")
        
        elif choice == "3":
            category = input("Enter category: ").strip()
            print(f"\nProducts in {category}:")
            for p in pm.search_by_category(category):
                print(f"  {p}")
        
        elif choice == "4":
            threshold = int(input("Enter threshold: "))
            low_stock = pm.get_low_stock_products(threshold)
            if low_stock:
                print(f"\nLow Stock Items (< {threshold}):")
                for p in low_stock:
                    print(f"  {p}")
            else:
                print("No low stock items")
        
        elif choice == "0":
            break


def customer_demo():
    """Customer management demo"""
    print("\n" + "=" * 60)
    print("CUSTOMER MANAGEMENT DEMO")
    print("=" * 60)
    
    cm = CustomerManager()
    
    while True:
        print("\n1. Add Customer")
        print("2. List All Customers")
        print("3. Search by Email")
        print("0. Back")
        
        choice = input("Enter choice: ").strip()
        
        if choice == "1":
            cid = input("Customer ID: ").strip()
            name = input("Name: ").strip()
            email = input("Email: ").strip()
            phone = input("Phone: ").strip()
            address = input("Address: ").strip()
            customer = Customer(cid, name, email, phone, address)
            cm.add_customer(customer)
        
        elif choice == "2":
            print("\nAll Customers:")
            for c in cm.list_all_customers():
                print(f"  {c}")
        
        elif choice == "3":
            email = input("Enter email: ").strip()
            customer = cm.search_by_email(email)
            if customer:
                print(f"  {customer}")
            else:
                print("Customer not found")
        
        elif choice == "0":
            break


def order_demo():
    """Order management demo"""
    print("\n" + "=" * 60)
    print("ORDER MANAGEMENT DEMO")
    print("=" * 60)
    
    om = OrderManager()
    
    while True:
        print("\n1. List All Orders")
        print("2. Get Customer Orders")
        print("3. Get Orders by Status")
        print("4. Total Revenue")
        print("0. Back")
        
        choice = input("Enter choice: ").strip()
        
        if choice == "1":
            print("\nAll Orders:")
            for o in om.list_all_orders():
                print(f"  {o}")
        
        elif choice == "2":
            cid = input("Enter Customer ID: ").strip()
            orders = om.get_customer_orders(cid)
            print(f"\nOrders for {cid}:")
            for o in orders:
                print(f"  {o}")
        
        elif choice == "3":
            status = input("Enter status: ").strip()
            orders = om.get_orders_by_status(status)
            print(f"\nOrders with status '{status}':")
            for o in orders:
                print(f"  {o}")
        
        elif choice == "4":
            revenue = om.get_total_revenue()
            print(f"\nTotal Revenue: ${revenue:.2f}")
        
        elif choice == "0":
            break


def payment_demo():
    """Payment processing demo"""
    print("\n" + "=" * 60)
    print("PAYMENT PROCESSING DEMO")
    print("=" * 60)
    
    while True:
        print("\n1. UPI Payment")
        print("2. Card Payment")
        print("3. Cash Payment")
        print("0. Back")
        
        choice = input("Enter choice: ").strip()
        
        if choice == "1":
            amount = float(input("Enter amount: "))
            oid = input("Order ID: ").strip()
            upi = input("UPI ID: ").strip()
            payment = UPIPayment(amount, oid, upi)
            payment.process_payment()
            payment.verify_payment()
        
        elif choice == "2":
            amount = float(input("Enter amount: "))
            oid = input("Order ID: ").strip()
            card = input("Card Number: ").strip()
            cvv = input("CVV: ").strip()
            expiry = input("Expiry (MM/YY): ").strip()
            payment = CardPayment(amount, oid, card, cvv, expiry)
            payment.process_payment()
            payment.verify_payment()
        
        elif choice == "3":
            amount = float(input("Enter amount: "))
            oid = input("Order ID: ").strip()
            cash_received = float(input("Cash received: "))
            payment = CashPayment(amount, oid)
            payment.process_payment(cash_received)
            payment.verify_payment()
        
        elif choice == "0":
            break


def notification_demo():
    """Notification demo"""
    print("\n" + "=" * 60)
    print("NOTIFICATION DEMO")
    print("=" * 60)
    
    while True:
        print("\n1. Send Email")
        print("2. Send SMS")
        print("3. Send WhatsApp")
        print("0. Back")
        
        choice = input("Enter choice: ").strip()
        
        if choice == "1":
            recipient = input("Recipient email: ").strip()
            subject = input("Subject: ").strip()
            body = input("Message: ").strip()
            email = EmailNotification(recipient, subject, body)
            email.send()
        
        elif choice == "2":
            phone = input("Recipient phone: ").strip()
            message = input("Message: ").strip()
            sms = SMSNotification(phone, message)
            sms.send()
        
        elif choice == "3":
            phone = input("Recipient phone: ").strip()
            message = input("Message: ").strip()
            whatsapp = WhatsAppNotification(phone, message)
            whatsapp.send()
        
        elif choice == "0":
            break


def report_demo():
    """Report generation demo"""
    print("\n" + "=" * 60)
    print("REPORTS DEMO")
    print("=" * 60)
    
    rm = ReportManager()
    
    while True:
        print("\n1. Sales Report")
        print("2. Inventory Report")
        print("3. Customer Report")
        print("4. Product Report")
        print("5. All Reports")
        print("0. Back")
        
        choice = input("Enter choice: ").strip()
        
        if choice == "1":
            rm.sales_report()
        elif choice == "2":
            rm.inventory_report()
        elif choice == "3":
            rm.customer_report()
        elif choice == "4":
            rm.product_report()
        elif choice == "5":
            rm.generate_all_reports()
        elif choice == "0":
            break


if __name__ == "__main__":
    # Run the full demo
    main()
    
    # Optional: Uncomment to use interactive menu
    # demo_menu()
