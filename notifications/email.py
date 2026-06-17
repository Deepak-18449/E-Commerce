"""Email Notification"""


class EmailNotification:
    """Send email notifications"""
    
    def __init__(self, recipient_email, subject, body):
        self.recipient_email = recipient_email
        self.subject = subject
        self.body = body
        self.status = 'pending'
    
    def send(self):
        """Send email notification"""
        print(f"Sending email to {self.recipient_email}")
        print(f"Subject: {self.subject}")
        print(f"Body: {self.body}")
        self.status = 'sent'
        print("Email sent successfully")
        return True
    
    def __repr__(self):
        return f"EmailNotification(To: {self.recipient_email}, Subject: {self.subject}, Status: {self.status})"
