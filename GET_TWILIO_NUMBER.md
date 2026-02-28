# How to Get a Valid Twilio Phone Number

## The Problem
The error shows: "The From phone number +918248708548 is not a valid, SMS-capable inbound phone number"

This means you need to **get a phone number from Twilio**, not use your personal number.

## Step-by-Step Solution

### Step 1: Log into Twilio Console
1. Go to https://console.twilio.com
2. Log in with your account

### Step 2: Get a Phone Number
1. In the left sidebar, click **"Phone Numbers"** → **"Manage"** → **"Buy a number"**
2. Click **"Buy a number"** button
3. Select your country (e.g., India, United States)
4. For SMS capability, check:
   - ✅ **SMS** 
   - ✅ **MMS** (if you want to send images)
5. Click **"Search"**
6. Choose a number from the list
7. Click **"Buy"** and confirm

### Step 3: Update the Code
Once you have your Twilio number (it will look like `+1234567890`), update it in:

**File: `sms_sender.py`** (line 16):
```python
self.from_number = os.getenv('TWILIO_PHONE_NUMBER', '+1234567890')  # Replace with YOUR Twilio number
```

Or set environment variable:
```bash
export TWILIO_PHONE_NUMBER="+1234567890"  # Your NEW Twilio number
```

### Step 4: Verify
- The number should appear in your Twilio Console under "Phone Numbers"
- It should show "SMS" and "MMS" capabilities
- Format: Must start with `+` and country code (e.g., `+1` for US, `+91` for India)

## Quick Fix (Temporary)
If you want to test without buying a number right now, the code will print SMS messages to console instead of sending them. But to actually send SMS, you **must** have a Twilio phone number.

## Cost
- Twilio trial accounts get a free number
- SMS costs vary by country (usually $0.0075 - $0.01 per SMS)
- Check pricing at: https://www.twilio.com/pricing

