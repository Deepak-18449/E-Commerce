"""Customer Manager"""
import json
import os
from .customer import Customer


class CustomerManager:
    """Manages customer operations"""
    
    def __init__(self, data_file='data/customers.json'):
        self.data_file = data_file
        self.customers = self.load_customers()
    
    def load_customers(self):
        """Load customers from JSON file"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                return {item['id']: Customer.from_dict(item) for item in data}
        return {}
    
    def save_customers(self):
        """Save customers to JSON file"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w') as f:
            customers_list = [c.to_dict() for c in self.customers.values()]
            json.dump(customers_list, f, indent=2)
    
    def add_customer(self, customer):
        """Add a new customer"""
        self.customers[customer.customer_id] = customer
        self.save_customers()
        print(f"Customer {customer.name} added successfully")
    
    def get_customer(self, customer_id):
        """Get customer by ID"""
        return self.customers.get(customer_id)
    
    def update_customer(self, customer_id, **kwargs):
        """Update customer details"""
        if customer_id in self.customers:
            customer = self.customers[customer_id]
            for key, value in kwargs.items():
                if hasattr(customer, key):
                    setattr(customer, key, value)
            self.save_customers()
            print(f"Customer {customer_id} updated successfully")
        else:
            print(f"Customer {customer_id} not found")
    
    def delete_customer(self, customer_id):
        """Delete a customer"""
        if customer_id in self.customers:
            del self.customers[customer_id]
            self.save_customers()
            print(f"Customer {customer_id} deleted successfully")
        else:
            print(f"Customer {customer_id} not found")
    
    def list_all_customers(self):
        """List all customers"""
        return list(self.customers.values())
    
    def search_by_email(self, email):
        """Search customer by email"""
        for customer in self.customers.values():
            if customer.email.lower() == email.lower():
                return customer
        return None
    
    def get_customer_orders(self, customer_id):
        """Get all orders of a customer"""
        customer = self.get_customer(customer_id)
        if customer:
            return customer.orders
        return []
