import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
import os

class EmailSender:
    def __init__(self):
        """Initialize email sender with Gmail SMTP"""
        # Configure these with your email credentials
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.sender_email = "anewtrack777@gmail.com"  # CHANGE THIS
        self.sender_password = "cerkksicywukpubj"   # CHANGE THIS (use app password)
    
    def send_email(self, to_email, subject, body, image_path=None):
        """Send email with optional image attachment"""
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Add body
            msg.attach(MIMEText(body, 'html'))
            
            # Add image if provided
            if image_path and os.path.exists(image_path):
                with open(image_path, 'rb') as f:
                    img_data = f.read()
                    image = MIMEImage(img_data, name=os.path.basename(image_path))
                    msg.attach(image)
            
            # Send email
            # Uncomment below when you add your credentials
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.sender_email, self.sender_password)
            server.send_message(msg)
            server.quit()
            
            print(f"📧 Email sent to: {to_email}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to send email to {to_email}: {str(e)}")
            return False
    
    def send_missing_alert(self, user_email, user_name, person_name, age, gender, last_seen, image_path):
        """Send missing person alert to app users"""
        subject = f"🚨 Missing Person Alert: {person_name}"
        
        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif;">
            <h2 style="color: #d32f2f;">Missing Person Alert</h2>
            <p>Dear {user_name},</p>
            <p>A missing person has been reported. Please help us find them:</p>
            
            <div style="background-color: #f5f5f5; padding: 15px; border-radius: 5px;">
                <p><strong>Name:</strong> {person_name}</p>
                <p><strong>Age:</strong> {age}</p>
                <p><strong>Gender:</strong> {gender}</p>
                <p><strong>Last Seen:</strong> {last_seen}</p>
            </div>
            
            <p style="margin-top: 20px;">
                If you have any information about this person, please contact the authorities immediately.
            </p>
            
            <p>Thank you for your cooperation.</p>
            <p><em>Missing Person Finder Team</em></p>
        </body>
        </html>
        """
        
        return self.send_email(user_email, subject, body, image_path)
    
    def send_to_authority(self, authority_email, authority_name, person_name, age, gender, last_seen, description, contact, image_path):
        """Send missing person info to hospitals/police/NGOs"""
        subject = f"Missing Person Report: {person_name}"
        
        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif;">
            <h2 style="color: #1976d2;">Missing Person Report</h2>
            <p>Dear {authority_name},</p>
            <p>We are reporting a missing person. Please keep an eye out for this individual:</p>
            
            <div style="background-color: #e3f2fd; padding: 15px; border-radius: 5px; margin: 15px 0;">
                <p><strong>Name:</strong> {person_name}</p>
                <p><strong>Age:</strong> {age}</p>
                <p><strong>Gender:</strong> {gender}</p>
                <p><strong>Last Seen:</strong> {last_seen}</p>
                <p><strong>Description:</strong> {description}</p>
                <p><strong>Contact Information:</strong> {contact}</p>
            </div>
            
            <p style="color: #d32f2f; font-weight: bold;">
                If this person is found at your facility, please contact the provided number immediately.
            </p>
            
            <p>Photo of the missing person is attached.</p>
            
            <p>Thank you for your cooperation.</p>
            <p><em>Missing Person Finder System</em></p>
        </body>
        </html>
        """
        
        return self.send_email(authority_email, subject, body, image_path)
    
    def send_match_notification(self, parent_contact, person_name, matches):
        """Notify parents when a match is found"""
        subject = f"✅ Potential Match Found for {person_name}"
        
        match_info = ""
        for i, match in enumerate(matches, 1):
            match_info += f"<li>Match {i}: {match['filename']} (Confidence: {match['confidence']}%)</li>"
        
        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif;">
            <h2 style="color: #4caf50;">Good News! Potential Match Found</h2>
            <p>Dear Parent/Guardian,</p>
            <p>Our face recognition system has found potential matches for <strong>{person_name}</strong>:</p>
            
            <ul style="background-color: #f1f8e9; padding: 15px; border-radius: 5px;">
                {match_info}
            </ul>
            
            <p style="margin-top: 20px; color: #d32f2f;">
                <strong>Important:</strong> Please verify these matches and contact the authorities to follow up on these leads.
            </p>
            
            <p>We hope this helps in finding your loved one.</p>
            <p><em>Missing Person Finder Team</em></p>
        </body>
        </html>
        """
        
        return self.send_email(parent_contact, subject, body)

# Test
if __name__ == "__main__":
    sender = EmailSender()
    print("Email sender initialized!")
    print("\n⚠️ IMPORTANT: Update sender_email and sender_password in the code!")
    print("Use Gmail App Password (not your regular password)")
    print("https://support.google.com/accounts/answer/185833")