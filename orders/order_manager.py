"""Order Manager"""
import json
import os
from .order import Order


class OrderManager:
    """Manages order operations"""
    
    def __init__(self, data_file='data/orders.json'):
        self.data_file = data_file
        self.orders = self.load_orders()
    
    def load_orders(self):
        """Load orders from JSON file"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                return {item['id']: Order.from_dict(item) for item in data}
        return {}
    
    def save_orders(self):
        """Save orders to JSON file"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w') as f:
            orders_list = [o.to_dict() for o in self.orders.values()]
            json.dump(orders_list, f, indent=2)
    
    def create_order(self, order):
        """Create a new order"""
        self.orders[order.order_id] = order
        self.save_orders()
        print(f"Order {order.order_id} created successfully")
        return order
    
    def get_order(self, order_id):
        """Get order by ID"""
        return self.orders.get(order_id)
    
    def update_order_status(self, order_id, status):
        """Update order status"""
        if order_id in self.orders:
            self.orders[order_id].status = status
            self.save_orders()
            print(f"Order {order_id} status updated to {status}")
        else:
            print(f"Order {order_id} not found")
    
    def cancel_order(self, order_id):
        """Cancel an order"""
        if order_id in self.orders:
            self.orders[order_id].status = 'cancelled'
            self.save_orders()
            print(f"Order {order_id} cancelled")
        else:
            print(f"Order {order_id} not found")
    
    def list_all_orders(self):
        """List all orders"""
        return list(self.orders.values())
    
    def get_customer_orders(self, customer_id):
        """Get all orders of a customer"""
        return [o for o in self.orders.values() if o.customer_id == customer_id]
    
    def get_orders_by_status(self, status):
        """Get orders by status"""
        return [o for o in self.orders.values() if o.status.lower() == status.lower()]
    
    def get_total_revenue(self):
        """Get total revenue from all orders"""
        return sum(o.total_amount for o in self.orders.values() if o.status != 'cancelled')
