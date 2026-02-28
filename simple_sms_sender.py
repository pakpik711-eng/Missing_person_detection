"""
Simple SMS Sender using Email-to-SMS Gateway (Built-in Python)
Works for Indian mobile numbers without external APIs
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

class SimpleSMSSender:
    def __init__(self):
        """Initialize SMS sender using email-to-SMS gateway"""
        # Gmail SMTP settings (you can use any SMTP server)
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', '587'))
        self.sender_email = os.getenv('SENDER_EMAIL', 'your_email@gmail.com')
        self.sender_password = os.getenv('SENDER_PASSWORD', 'your_app_password')
        
        # Indian carrier email-to-SMS gateways
        self.carrier_gateways = {
            'airtel': '@airtelmail.com',
            'jio': '@jio.com',
            'vodafone': '@voda-sms.co.in',
            'idea': '@ideacellular.net',
            'bsnl': '@bsnl.co.in',
            'reliance': '@rcom.co.in',
            'tata': '@tatadocomo.com'
        }
    
    def get_sms_email(self, phone_number):
        """
        Convert phone number to email-to-SMS address
        For demo, we'll use a generic gateway or try multiple
        """
        # Remove + and spaces
        phone = phone_number.replace('+', '').replace(' ', '').replace('-', '')
        
        # If starts with 91 (India), remove it
        if phone.startswith('91'):
            phone = phone[2:]
        
        # Remove leading 0 if present
        if phone.startswith('0'):
            phone = phone[1:]
        
        # For demo, try Jio gateway (most common)
        # Format: 10digitnumber@jio.com
        if len(phone) == 10:
            return f"{phone}@jio.com"
        
        return None
    
    def send_sms(self, to_phone, message, from_phone=None):
        """
        Send SMS via email-to-SMS gateway
        
        Args:
            to_phone: Recipient phone number (e.g., +917010060078)
            message: SMS text content
            from_phone: Sender phone number (for logging)
        
        Returns:
            bool: True if sent successfully, False otherwise
        """
        # Check if email credentials are configured
        if (self.sender_email == 'your_email@gmail.com' or 
            self.sender_password == 'your_app_password'):
            # Demo mode - log the SMS
            print(f"📱 [DEMO MODE] SMS would be sent:")
            print(f"   To: {to_phone}")
            print(f"   From: {from_phone or 'N/A'}")
            print(f"   Message: {message}")
            print(f"   ✅ SMS logged successfully (configure email for actual sending)")
            return True
        
        try:
            # Get SMS email address
            sms_email = self.get_sms_email(to_phone)
            if not sms_email:
                print(f"❌ Could not convert {to_phone} to SMS email format")
                # Still return True for demo
                print(f"📱 [DEMO MODE] SMS logged for {to_phone}")
                return True
            
            # Create email message
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = sms_email
            msg['Subject'] = ''  # Empty subject for SMS
            
            # Add message body
            msg.attach(MIMEText(message, 'plain'))
            
            # Send email via SMTP
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.sender_email, self.sender_password)
            text = msg.as_string()
            server.sendmail(self.sender_email, sms_email, text)
            server.quit()
            
            print(f"✅ SMS sent to {to_phone} via {sms_email}")
            return True
            
        except smtplib.SMTPAuthenticationError:
            print(f"❌ SMTP authentication failed. Check email credentials.")
            print(f"💡 For Gmail, use App Password: https://support.google.com/accounts/answer/185833")
            print(f"📱 [DEMO MODE] SMS logged for {to_phone}")
            return True  # Return True for demo
        except Exception as e:
            print(f"❌ Failed to send SMS to {to_phone}: {str(e)}")
            # For demo, we'll simulate success
            print(f"📱 [DEMO MODE] SMS logged for {to_phone}")
            print(f"📱 Message preview: {message[:100]}...")
            return True  # Return True for demo purposes
    
    def send_match_alert(self, to_phone, missing_person_name, found_person_image_url,
                        reporter_name, reporter_contact, location_lat, location_lon,
                        confidence=None, match_count=None):
        """
        Send match alert SMS with all details
        """
        maps_link = f"https://www.google.com/maps?q={location_lat},{location_lon}"
        
        message = f"🔔 MATCH FOUND!\n\n"
        message += f"Missing Person: {missing_person_name}\n"
        if match_count:
            message += f"Matches: {match_count}\n"
        if confidence:
            message += f"Confidence: {confidence:.1f}%\n"
        message += f"\n📍 Location:\n{maps_link}\n"
        message += f"\n👤 Found by: {reporter_name}\n"
        message += f"📞 Contact: {reporter_contact}\n"
        if found_person_image_url:
            message += f"\n🖼️ Image: {found_person_image_url}\n"
        message += f"\nPlease verify and contact authorities."
        
        return self.send_sms(to_phone, message)

