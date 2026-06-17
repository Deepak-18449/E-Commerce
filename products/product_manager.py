"""Product Manager"""
import json
import os
from .product import Product


class ProductManager:
    """Manages product operations"""
    
    def __init__(self, data_file='data/products.json'):
        self.data_file = data_file
        self.products = self.load_products()
    
    def load_products(self):
        """Load products from JSON file"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                return {item['id']: Product.from_dict(item) for item in data}
        return {}
    
    def save_products(self):
        """Save products to JSON file"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w') as f:
            products_list = [p.to_dict() for p in self.products.values()]
            json.dump(products_list, f, indent=2)
    
    def add_product(self, product):
        """Add a new product"""
        self.products[product.product_id] = product
        self.save_products()
        print(f"Product {product.name} added successfully")
    
    def get_product(self, product_id):
        """Get product by ID"""
        return self.products.get(product_id)
    
    def update_product(self, product_id, **kwargs):
        """Update product details"""
        if product_id in self.products:
            product = self.products[product_id]
            for key, value in kwargs.items():
                if hasattr(product, key):
                    setattr(product, key, value)
            self.save_products()
            print(f"Product {product_id} updated successfully")
        else:
            print(f"Product {product_id} not found")
    
    def delete_product(self, product_id):
        """Delete a product"""
        if product_id in self.products:
            del self.products[product_id]
            self.save_products()
            print(f"Product {product_id} deleted successfully")
        else:
            print(f"Product {product_id} not found")
    
    def list_all_products(self):
        """List all products"""
        return list(self.products.values())
    
    def search_by_category(self, category):
        """Search products by category"""
        return [p for p in self.products.values() if p.category.lower() == category.lower()]
    
    def get_low_stock_products(self, threshold=10):
        """Get products with low stock"""
        return [p for p in self.products.values() if p.stock < threshold]
