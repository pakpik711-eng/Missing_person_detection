# SMS Delivery Troubleshooting Guide

## The Issue: "SMS Sent" But Not Received

When you see `📱 SMS sent to +919360477284 (SID: ...)`, it means:
- ✅ Twilio **accepted** your request
- ✅ Message is **queued** for delivery
- ❓ But **delivery is not guaranteed**

## Why SMS Might Not Be Delivered

### 1. **Trial Account Limitations** ⚠️
- **Trial accounts** can only send to **verified numbers**
- Even if it shows "sent", delivery may be blocked
- **Solution**: Verify the recipient number in Twilio Console

### 2. **MMS with Images** 📷
- MMS (with images) has **higher failure rates** than SMS
- Some carriers block MMS from unknown numbers
- Images may not load if URL is not publicly accessible
- **Solution**: Try sending SMS without image first

### 3. **International Delivery** 🌍
- US number sending to India can have delays
- Some carriers block international SMS
- Delivery can take 5-30 minutes
- **Solution**: Wait and check spam folder

### 4. **Number Format Issues** 📱
- Wrong country code
- Invalid number format
- **Solution**: Ensure number is `+919360477284` format

## ✅ How to Fix

### Step 1: Verify Recipient Number (Trial Accounts)

1. Go to: https://console.twilio.com/us1/develop/phone-numbers/verified
2. Click **"Add a new Caller ID"**
3. Enter: `+919360477284` (the recipient number)
4. Twilio will call/SMS a verification code
5. Enter the code to verify

### Step 2: Check Message Status in Twilio Console

1. Go to: https://console.twilio.com/us1/monitor/logs/sms
2. Find your message by SID (from terminal)
3. Check the **Status**:
   - `delivered` = ✅ Received
   - `sent` = ⏳ In transit
   - `undelivered` = ❌ Failed
   - `failed` = ❌ Error

### Step 3: Test Without Image (SMS Only)

The code now tries to send MMS (with image). Try sending SMS only first:

1. Temporarily disable image sending
2. Test with text-only SMS
3. If SMS works, the issue is with MMS/image

### Step 4: Check Your Twilio Account

1. Go to: https://console.twilio.com/us1/develop/billing/overview
2. Check if you have **credits/balance**
3. Trial accounts have limited credits
4. Upgrade if needed

## 🔍 Debugging Steps

### Check Message Logs

In Twilio Console → Monitor → Logs → SMS:
- Look for your message SID
- Check error messages
- See delivery status

### Test with Simple SMS

Try sending a simple test SMS first:
```python
# Test message
sms_sender.send_sms("+919360477284", "Test message - no image")
```

### Check Image URL

If using MMS, ensure the image URL is:
- ✅ Publicly accessible
- ✅ Valid HTTP/HTTPS URL
- ✅ Image file exists
- ❌ Local file paths won't work

## 💡 Common Solutions

### Solution 1: Verify Number (Easiest)
- Verify recipient number in Twilio Console
- This is required for trial accounts

### Solution 2: Upgrade Account
- Upgrade to paid Twilio account
- Can send to any number without verification

### Solution 3: Use SMS Only (No Image)
- Remove image from MMS
- Send text-only SMS
- Higher delivery success rate

### Solution 4: Check Delivery Status
- Wait 5-10 minutes
- Check Twilio Console logs
- Status will show if delivered

## 📊 Understanding Status Codes

- **queued**: Message is waiting to be sent
- **sending**: Message is being sent
- **sent**: Message sent to carrier (not yet delivered)
- **delivered**: ✅ Message received by recipient
- **undelivered**: ❌ Carrier couldn't deliver
- **failed**: ❌ Error occurred

## 🎯 Quick Test

1. **Verify your number** in Twilio Console
2. **Send a test SMS** (without image)
3. **Check Twilio logs** for status
4. **Wait 5-10 minutes** for delivery
5. **Check spam folder** on recipient phone

---

**Most Common Issue**: Trial accounts need verified numbers. Verify the recipient number first!

