# SMS Notification Setup Guide

This app sends SMS notifications to registered users when a found person matches a missing person report.

## Prerequisites

1. **Twilio Account**: Sign up at https://www.twilio.com (free trial available)
2. **Twilio Phone Number**: Get a phone number from Twilio dashboard

## Installation

```bash
pip install twilio
```

## Configuration

### Option 1: Environment Variables (Recommended)

Set these environment variables before running the app:

```bash

### Option 2: Direct Configuration

Edit `sms_sender.py` and replace the placeholder values:

```python
self.account_sid = 'your_account_sid_here'
self.auth_token = 'your_auth_token_here'
self.from_number = '+1234567890'
```

## Getting Twilio Credentials

1. Sign up at https://www.twilio.com
2. Go to Console Dashboard
3. Find your **Account SID** and **Auth Token**
4. Get a phone number from "Phone Numbers" → "Manage" → "Buy a number"

## Phone Number Format

Phone numbers must be in E.164 format:
- US: `+1234567890`
- International: `+[country code][number]`

The app will automatically format numbers, but ensure registered users provide phone numbers with country codes.

## How It Works

1. When a found person is reported via mobile app
2. Face recognition finds matches in the database
3. For each match:
   - Finds the missing person record
   - Extracts phone number from contact info or registered users table
   - Sends SMS with:
     - Found person's image (MMS)
     - Location (Google Maps link)
     - Reporter contact details
     - Match confidence

## Testing

Without Twilio configured, the app will print SMS messages to console instead of sending them.

## Troubleshooting

- **"SMS not configured"**: Set up Twilio credentials
- **"No phone number found"**: Ensure missing person contact is a phone number or user registered with phone
- **Image not sending**: MMS requires Twilio account with MMS enabled (may need upgrade from trial)

