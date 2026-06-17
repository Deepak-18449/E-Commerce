"""UPI Payment Processing"""
import uuid
from .payment import Payment


class UPIPayment(Payment):
    """UPI payment method"""
    
    def __init__(self, amount, order_id, upi_id):
        super().__init__(amount, order_id)
        self.upi_id = upi_id
        self.payment_method = 'UPI'
    
    def process_payment(self):
        """Process UPI payment"""
        print(f"Processing UPI payment for {self.upi_id}")
        self.transaction_id = f"UPI_{uuid.uuid4().hex[:8].upper()}"
        self.status = 'completed'
        print(f"UPI payment successful. Transaction ID: {self.transaction_id}")
        return True
    
    def verify_payment(self):
        """Verify UPI payment"""
        if self.status == 'completed' and self.transaction_id:
            print(f"UPI payment verified. Transaction ID: {self.transaction_id}")
            return True
        return False
    
    def __repr__(self):
        return f"UPIPayment(UPI: {self.upi_id}, Amount: ${self.amount}, Status: {self.status})"
