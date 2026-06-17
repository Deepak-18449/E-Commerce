"""Cash Payment Processing"""
import uuid
from .payment import Payment


class CashPayment(Payment):
    """Cash payment method"""
    
    def __init__(self, amount, order_id):
        super().__init__(amount, order_id)
        self.payment_method = 'Cash'
        self.cash_received = None
    
    def process_payment(self, cash_amount=None):
        """Process cash payment"""
        print(f"Processing cash payment for amount: ${self.amount}")
        
        if cash_amount is None:
            cash_amount = self.amount
        
        self.cash_received = cash_amount
        
        if cash_amount < self.amount:
            self.status = 'insufficient_funds'
            print(f"Insufficient cash. Required: ${self.amount}, Received: ${cash_amount}")
            return False
        
        self.transaction_id = f"CASH_{uuid.uuid4().hex[:8].upper()}"
        self.status = 'completed'
        
        change = cash_amount - self.amount
        if change > 0:
            print(f"Payment successful. Change: ${change}")
        else:
            print("Payment successful. No change required.")
        
        print(f"Transaction ID: {self.transaction_id}")
        return True
    
    def verify_payment(self):
        """Verify cash payment"""
        if self.status == 'completed' and self.transaction_id:
            print(f"Cash payment verified. Transaction ID: {self.transaction_id}")
            return True
        return False
    
    def get_change(self):
        """Calculate and return change"""
        if self.cash_received:
            return self.cash_received - self.amount
        return 0
    
    def __repr__(self):
        return f"CashPayment(Amount: ${self.amount}, Cash Received: ${self.cash_received}, Status: {self.status})"
