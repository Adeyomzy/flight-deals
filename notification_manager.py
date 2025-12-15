import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os


load_dotenv()

class NotificationManager:
    """Handles sending flight deal notifications via email and console"""
    
    def __init__(self):
        self.email = os.getenv("MY_EMAIL")
        self.password = os.getenv("MY_EMAIL_PASSWORD")
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
    
    def send_email(self, to_email, subject, body):
        """Send email notification"""
        if not self.email or not self.password:
            print("Email credentials not configured. Skipping email notification.")
            return False
        
        try:
            msg = MIMEMultipart()
            msg['From'] = self.email
            msg['To'] = to_email
            msg['Subject'] = subject
            
            msg.attach(MIMEText(body, 'html'))
            
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email, self.password)
            server.send_message(msg)
            server.quit()
            
            print(f"✓ Email sent to {to_email}")
            return True
        except Exception as e:
            print(f"✗ Failed to send email: {e}")
            return False
    
    def send_flight_deal_notification(self, flight, recipient_email):
        """Send formatted flight deal notification"""
        subject = f"✈️ Flight Deal Alert: {flight['from_city']} → {flight['to_city']}"
        
        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif;">
            <h2 style="color: #2c3e50;">🎉 Great Flight Deal Found!</h2>
            
            <div style="background-color: #ecf0f1; padding: 20px; border-radius: 10px;">
                <h3 style="color: #e74c3c;">₦{flight['price']:,}</h3>
                
                <p><strong>Route:</strong> {flight['from_city']} ({flight['from_airport_code']}) → {flight['to_city']} ({flight['to_airport_code']})</p>
                
                <p><strong>Date:</strong> {flight['flight_date']}</p>
                
                <p><strong>Month:</strong> {flight['month']}</p>
                
                <a href="{flight['booking_link']}" style="
                    display: inline-block;
                    background-color: #3498db;
                    color: white;
                    padding: 10px 20px;
                    text-decoration: none;
                    border-radius: 5px;
                    margin-top: 10px;
                ">Book Now</a>
            </div>
            
            <p style="color: #7f8c8d; font-size: 12px; margin-top: 20px;">This is an automated notification from Flight Deals Tracker</p>
        </body>
        </html>
        """
        
        return self.send_email(recipient_email, subject, body)
    
    def print_flight_deal(self, flight):
        """Print flight deal to console in a formatted way"""
        print("\n" + "="*50)
        print(f"✈️  FLIGHT DEAL FOUND!")
        print("="*50)
        print(f"From: {flight['from_city']} ({flight['from_airport_code']})")
        print(f"To: {flight['to_city']} ({flight['to_airport_code']})")
        print(f"Date: {flight['flight_date']}")
        print(f"Price: ₦{flight['price']:,}")
        print(f"Book: {flight['booking_link']}")
        print("="*50 + "\n")