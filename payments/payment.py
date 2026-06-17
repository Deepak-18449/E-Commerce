"""Payment processing base class"""
from abc import ABC, abstractmethod


class Payment(ABC):
    """Abstract base class for payment methods"""
    
    def __init__(self, amount, order_id):
        self.amount = amount
        self.order_id = order_id
        self.status = 'pending'
        self.transaction_id = None
    
    @abstractmethod
    def process_payment(self):
        """Process the payment"""
        pass
    
    @abstractmethod
    def verify_payment(self):
        """Verify the payment"""
        pass
    
    def __repr__(self):
        return f"{self.__class__.__name__}(Amount: ${self.amount}, Order: {self.order_id}, Status: {self.status})"
