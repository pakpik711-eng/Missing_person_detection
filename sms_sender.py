"""
SMS Sender using Twilio API
Install: pip install twilio
"""
import os
from twilio.rest import Client
from twilio.base.exceptions import TwilioException

class SMSSender:
    def __init__(self):
        """Initialize SMS sender with Twilio credentials"""
        # Get credentials from environment variables or set defaults
        # You can also set these directly, but environment variables are safer
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.from_number = os.getenv('TWILIO_PHONE_NUMBER')  # Your Twilio phone number (US number from Twilio)
        
        # Text-only mode: Set to True to always send SMS without images (higher delivery success rate)
        # Set via environment variable: export SMS_TEXT_ONLY=true
        self.text_only_mode = os.getenv('SMS_TEXT_ONLY', 'false').lower() == 'true'
        
        # Initialize Twilio client
        try:
            if self.account_sid and self.account_sid != 'your_account_sid_here' and self.auth_token and self.auth_token != 'your_auth_token_here':
                self.client = Client(self.account_sid, self.auth_token)
                # Verify the phone number is valid
                try:
                    # Try to fetch the number to verify it exists
                    incoming_numbers = self.client.incoming_phone_numbers.list()
                    valid_numbers = [num.phone_number for num in incoming_numbers]
                    if self.from_number not in valid_numbers:
                        print(f"⚠️  WARNING: {self.from_number} is not a valid Twilio number in your account.")
                        print(f"📋 Your valid Twilio numbers: {valid_numbers if valid_numbers else 'None - Please buy a number'}")
                        print(f"💡 See GET_TWILIO_NUMBER.md for instructions to get a valid number.")
                        # Don't disable client, but it will fail when sending
                except Exception as verify_error:
                    print(f"⚠️  Could not verify Twilio number: {str(verify_error)}")
            else:
                self.client = None
        except Exception as e:
            print(f"⚠️  Twilio client initialization failed: {str(e)}")
            self.client = None
    
    def send_sms(self, to_phone, message, image_url=None):
        """
        Send SMS message with optional image URL
        
        Args:
            to_phone: Recipient phone number (E.164 format: +1234567890)
            message: Text message content
            image_url: Optional URL to image (MMS)
        
        Returns:
            bool: True if sent successfully, False otherwise
        """
        if not self.client:
            print(f"⚠️  SMS not configured. Would send to {to_phone}: {message[:50]}...")
            print(f"💡 Configure Twilio credentials in sms_sender.py or set environment variables")
            return False
        
        try:
            # Clean phone number (remove spaces, dashes, etc.)
            to_phone = ''.join(filter(lambda x: x.isdigit() or x == '+', to_phone))
            if not to_phone.startswith('+'):
                # Try to detect country code
                # If starts with 91, assume India
                if to_phone.startswith('91') and len(to_phone) >= 12:
                    to_phone = '+' + to_phone
                # If starts with 0 (common in India), remove leading 0 and add +91
                elif to_phone.startswith('0') and len(to_phone) == 11:
                    to_phone = '+91' + to_phone[1:]
                # Otherwise assume US number
                else:
                    to_phone = '+1' + to_phone.lstrip('1')
            
            # Send SMS
            if image_url:
                # Send MMS with image
                print(f"📤 Sending MMS to {to_phone}...")
                message_obj = self.client.messages.create(
                    body=message,
                    media_url=[image_url],
                    from_=self.from_number,
                    to=to_phone
                )
            else:
                # Send regular SMS
                print(f"📤 Sending SMS to {to_phone}...")
                message_obj = self.client.messages.create(
                    body=message,
                    from_=self.from_number,
                    to=to_phone
                )
            
            # Check message status
            status = message_obj.status
            print(f"📱 SMS queued to {to_phone} (SID: {message_obj.sid}, Status: {status})")
            
            # Note: Status can be: queued, sending, sent, delivered, undelivered, failed
            if status in ['queued', 'sending', 'sent']:
                print(f"⏳ Message is {status}. Delivery may take a few moments.")
            elif status == 'delivered':
                print(f"✅ Message delivered successfully!")
            elif status in ['undelivered', 'failed']:
                print(f"⚠️  Message status: {status}. May not be delivered.")
            
            return True
            
        except TwilioException as e:
            error_msg = str(e)
            print(f"❌ Failed to send SMS to {to_phone}: {error_msg}")
            # Check if it's the phone number error
            if "not a valid" in error_msg and "phone number" in error_msg:
                print(f"💡 ERROR: Your Twilio 'from' number ({self.from_number}) is not valid!")
                print(f"📋 Action required: Get a phone number from Twilio Console")
                print(f"🔗 See GET_TWILIO_NUMBER.md for step-by-step instructions")
                print(f"🌐 Or visit: https://console.twilio.com/us1/develop/phone-numbers/manage/incoming")
            return False
        except Exception as e:
            print(f"❌ Error sending SMS to {to_phone}: {str(e)}")
            return False
    
    def send_found_person_alert(self, to_phone, missing_person_name, found_person_image_url, 
                                reporter_name, reporter_contact, location_lat, location_lon, 
                                confidence=None, match_count=None, text_only=False):
        """
        Send SMS alert when a found person matches a missing person
        
        Args:
            to_phone: Phone number of the person who reported the missing person
            missing_person_name: Name of the missing person
            found_person_image_url: URL to the found person's image
            reporter_name: Name of person who found them
            reporter_contact: Contact info of finder
            location_lat: Latitude where found
            location_lon: Longitude where found
            confidence: Match confidence percentage
            match_count: Number of matches found
            text_only: If True, send text-only SMS (no image). If False, try MMS first, fallback to text-only
        """
        # Create Google Maps link
        maps_link = f"https://www.google.com/maps?q={location_lat},{location_lon}"
        
        # Build message
        message = f"🔔 POTENTIAL MATCH FOUND!\n\n"
        message += f"Missing Person: {missing_person_name}\n"
        if match_count:
            message += f"Matches Found: {match_count}\n"
        if confidence:
            message += f"Confidence: {confidence:.1f}%\n"
        message += f"\n📍 Location:\n{maps_link}\n"
        message += f"\n👤 Found by: {reporter_name}\n"
        message += f"📞 Contact: {reporter_contact}\n"
        if found_person_image_url and not text_only:
            message += f"\n📷 Image: {found_person_image_url}\n"
        message += f"\nView details in the app.\n"
        message += f"\nPlease verify and contact authorities if confirmed."
        
        # Check if text-only mode is enabled globally or for this specific call
        use_text_only = text_only or self.text_only_mode
        
        if use_text_only:
            print(f"📝 Sending text-only SMS (no image) to {to_phone}")
            if self.text_only_mode:
                print(f"💡 Text-only mode enabled (set SMS_TEXT_ONLY=true or text_only=True)")
            return self.send_sms(to_phone, message, image_url=None)
        
        # Try MMS with image first
        print(f"📤 Attempting to send MMS (with image) to {to_phone}")
        success = self.send_sms(to_phone, message, found_person_image_url)
        
        # If MMS fails, fallback to text-only SMS
        if not success:
            print(f"⚠️  MMS failed, falling back to text-only SMS...")
            # Update message to indicate image URL is available separately
            if found_person_image_url:
                fallback_message = message.replace(
                    f"\n📷 Image: {found_person_image_url}\n",
                    f"\n📷 Image available at: {found_person_image_url}\n"
                )
            else:
                fallback_message = message
            return self.send_sms(to_phone, fallback_message, image_url=None)
        
        return success

