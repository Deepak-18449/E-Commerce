"""Customer model"""


class Customer:
    """Represents a customer in the e-commerce system"""
    
    def __init__(self, customer_id, name, email, phone, address):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone
        self.address = address
        self.orders = []
    
    def __repr__(self):
        return f"Customer({self.customer_id}, {self.name}, {self.email})"
    
    def to_dict(self):
        return {
            'id': self.customer_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'orders': self.orders
        }
    
    @staticmethod
    def from_dict(data):
        customer = Customer(data['id'], data['name'], data['email'], data['phone'], data['address'])
        customer.orders = data.get('orders', [])
        return customer
