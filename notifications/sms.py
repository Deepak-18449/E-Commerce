"""SMS Notification"""


class SMSNotification:
    """Send SMS notifications"""
    
    def __init__(self, recipient_phone, message):
        self.recipient_phone = recipient_phone
        self.message = message
        self.status = 'pending'
    
    def send(self):
        """Send SMS notification"""
        print(f"Sending SMS to {self.recipient_phone}")
        print(f"Message: {self.message}")
        self.status = 'sent'
        print("SMS sent successfully")
        return True
    
    def __repr__(self):
        return f"SMSNotification(To: {self.recipient_phone}, Status: {self.status})"
