"""Report Manager"""
from products.product_manager import ProductManager
from orders.order_manager import OrderManager
from customers.customer_manager import CustomerManager


class ReportManager:
    """Generate various reports for the e-commerce system"""
    
    def __init__(self):
        self.product_manager = ProductManager()
        self.order_manager = OrderManager()
        self.customer_manager = CustomerManager()
    
    def sales_report(self):
        """Generate sales report"""
        print("=" * 50)
        print("SALES REPORT")
        print("=" * 50)
        total_orders = len(self.order_manager.orders)
        total_revenue = self.order_manager.get_total_revenue()
        print(f"Total Orders: {total_orders}")
        print(f"Total Revenue: ${total_revenue:.2f}")
        print(f"Average Order Value: ${total_revenue/total_orders:.2f}" if total_orders > 0 else "No orders")
        print()
    
    def inventory_report(self):
        """Generate inventory report"""
        print("=" * 50)
        print("INVENTORY REPORT")
        print("=" * 50)
        products = self.product_manager.list_all_products()
        total_items = sum(p.stock for p in products)
        total_value = sum(p.stock * p.price for p in products)
        print(f"Total Products: {len(products)}")
        print(f"Total Items in Stock: {total_items}")
        print(f"Total Inventory Value: ${total_value:.2f}")
        
        low_stock = self.product_manager.get_low_stock_products(10)
        if low_stock:
            print(f"\nLow Stock Alert ({len(low_stock)} items):")
            for product in low_stock:
                print(f"  - {product.name}: {product.stock} units")
        print()
    
    def customer_report(self):
        """Generate customer report"""
        print("=" * 50)
        print("CUSTOMER REPORT")
        print("=" * 50)
        customers = self.customer_manager.list_all_customers()
        print(f"Total Customers: {len(customers)}")
        print(f"\nTop Customers (by orders):")
        customer_orders = {}
        for customer in customers:
            orders = self.order_manager.get_customer_orders(customer.customer_id)
            if orders:
                customer_orders[customer.name] = len(orders)
        
        for name, order_count in sorted(customer_orders.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"  - {name}: {order_count} orders")
        print()
    
    def product_report(self):
        """Generate product report"""
        print("=" * 50)
        print("PRODUCT REPORT")
        print("=" * 50)
        products = self.product_manager.list_all_products()
        print(f"Total Products: {len(products)}")
        
        # Group by category
        categories = {}
        for product in products:
            if product.category not in categories:
                categories[product.category] = 0
            categories[product.category] += 1
        
        print(f"\nProducts by Category:")
        for category, count in sorted(categories.items()):
            print(f"  - {category}: {count} products")
        print()
    
    def generate_all_reports(self):
        """Generate all reports"""
        self.sales_report()
        self.inventory_report()
        self.customer_report()
        self.product_report()
