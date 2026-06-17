"""Order model"""
from datetime import datetime


class Order:
    """Represents an order in the e-commerce system"""
    
    def __init__(self, order_id, customer_id, items, total_amount, status='pending'):
        self.order_id = order_id
        self.customer_id = customer_id
        self.items = items  # List of {product_id, quantity, price}
        self.total_amount = total_amount
        self.status = status  # pending, processing, shipped, delivered
        self.order_date = datetime.now().isoformat()
    
    def __repr__(self):
        return f"Order({self.order_id}, Customer: {self.customer_id}, Amount: ${self.total_amount}, Status: {self.status})"
    
    def to_dict(self):
        return {
            'id': self.order_id,
            'customer_id': self.customer_id,
            'items': self.items,
            'total_amount': self.total_amount,
            'status': self.status,
            'order_date': self.order_date
        }
    
    @staticmethod
    def from_dict(data):
        order = Order(data['id'], data['customer_id'], data['items'], data['total_amount'], data.get('status', 'pending'))
        order.order_date = data['order_date']
        return order
