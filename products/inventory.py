"""Inventory Management"""
from .product_manager import ProductManager


class Inventory:
    """Manages inventory operations"""
    
    def __init__(self):
        self.product_manager = ProductManager()
    
    def check_stock(self, product_id):
        """Check stock availability"""
        product = self.product_manager.get_product(product_id)
        if product:
            return product.stock
        return None
    
    def update_stock(self, product_id, quantity):
        """Update stock quantity"""
        product = self.product_manager.get_product(product_id)
        if product:
            product.stock = quantity
            self.product_manager.save_products()
            print(f"Stock updated for {product.name}: {quantity}")
        else:
            print(f"Product {product_id} not found")
    
    def decrease_stock(self, product_id, quantity):
        """Decrease stock after purchase"""
        product = self.product_manager.get_product(product_id)
        if product:
            if product.stock >= quantity:
                product.stock -= quantity
                self.product_manager.save_products()
                print(f"Stock decreased for {product.name}: -{quantity}")
                return True
            else:
                print(f"Insufficient stock for {product.name}")
                return False
        return False
    
    def increase_stock(self, product_id, quantity):
        """Increase stock (restock)"""
        product = self.product_manager.get_product(product_id)
        if product:
            product.stock += quantity
            self.product_manager.save_products()
            print(f"Stock increased for {product.name}: +{quantity}")
        else:
            print(f"Product {product_id} not found")
    
    def get_inventory_value(self):
        """Get total inventory value"""
        total = 0
        for product in self.product_manager.list_all_products():
            total += product.price * product.stock
        return total
    
    def get_low_stock_alert(self, threshold=10):
        """Get low stock alert"""
        low_stock = self.product_manager.get_low_stock_products(threshold)
        return low_stock
