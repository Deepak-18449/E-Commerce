"""WhatsApp Notification"""


class WhatsAppNotification:
    """Send WhatsApp notifications"""
    
    def __init__(self, recipient_phone, message):
        self.recipient_phone = recipient_phone
        self.message = message
        self.status = 'pending'
    
    def send(self):
        """Send WhatsApp notification"""
        print(f"Sending WhatsApp message to {self.recipient_phone}")
        print(f"Message: {self.message}")
        self.status = 'sent'
        print("WhatsApp message sent successfully")
        return True
    
    def __repr__(self):
        return f"WhatsAppNotification(To: {self.recipient_phone}, Status: {self.status})"
