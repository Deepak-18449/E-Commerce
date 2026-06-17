"""Card Payment Processing"""
import uuid
from .payment import Payment


class CardPayment(Payment):
    """Card payment method"""
    
    def __init__(self, amount, order_id, card_number, cvv, expiry):
        super().__init__(amount, order_id)
        self.card_number = self._mask_card(card_number)
        self.cvv = cvv
        self.expiry = expiry
        self.payment_method = 'Card'
    
    @staticmethod
    def _mask_card(card_number):
        """Mask card number for security"""
        return f"****-****-****-{card_number[-4:]}"
    
    def process_payment(self):
        """Process card payment"""
        print(f"Processing card payment for {self.card_number}")
        # Validate card
        if not self._validate_card():
            self.status = 'failed'
            print("Card validation failed")
            return False
        
        self.transaction_id = f"CARD_{uuid.uuid4().hex[:8].upper()}"
        self.status = 'completed'
        print(f"Card payment successful. Transaction ID: {self.transaction_id}")
        return True
    
    def _validate_card(self):
        """Validate card details"""
        # Simple validation
        if len(self.cvv) != 3:
            return False
        return True
    
    def verify_payment(self):
        """Verify card payment"""
        if self.status == 'completed' and self.transaction_id:
            print(f"Card payment verified. Transaction ID: {self.transaction_id}")
            return True
        return False
    
    def __repr__(self):
        return f"CardPayment(Card: {self.card_number}, Amount: ${self.amount}, Status: {self.status})"
