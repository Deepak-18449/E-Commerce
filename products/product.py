"""Product model"""


class Product:
    """Represents a product in the e-commerce system"""
    
    def __init__(self, product_id, name, price, category, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.category = category
        self.stock = stock
    
    def __repr__(self):
        return f"Product({self.product_id}, {self.name}, ${self.price}, {self.category}, stock={self.stock})"
    
    def to_dict(self):
        return {
            'id': self.product_id,
            'name': self.name,
            'price': self.price,
            'category': self.category,
            'stock': self.stock
        }
    
    @staticmethod
    def from_dict(data):
        return Product(data['id'], data['name'], data['price'], data['category'], data['stock'])
