# Admin Dashboard & SMS Setup Guide

## ✅ What's Been Implemented

### 1. Admin Dashboard (`/admin`)
- ✅ View all found person reports
- ✅ Display reported images (found person photos)
- ✅ Display matched images (database images)
- ✅ Show match confidence scores
- ✅ Real-time updates (auto-refresh every 8 seconds)

### 2. SMS Functionality
- ✅ Send SMS button on each match
- ✅ Sends to: `+917010060078` (demo number)
- ✅ From: `+918248708548` (your number)
- ✅ Includes all match details, location, and image URL

## 🚀 How to Use

### Step 1: Access Admin Dashboard

1. Start Flask server:
   ```bash
   python3 app.py
   ```

2. Open browser:
   ```
   http://localhost:5000/admin
   ```
   Or from another device:
   ```
   http://YOUR_LAN_IP:5000/admin
   ```

### Step 2: View Reports

- The dashboard shows all found person reports
- Each report shows:
  - **Reported Image**: Photo submitted by reporter
  - **Matched Images**: Database images that matched
  - **Confidence Scores**: Match accuracy percentage
  - **Location**: GPS coordinates with Google Maps link
  - **Reporter Details**: Name and contact

### Step 3: Send SMS

1. When a match is found, you'll see a button:
   ```
   📱 Send SMS to +917010060078
   ```

2. Click the button to send SMS with:
   - Match details
   - Location (Google Maps link)
   - Reporter contact
   - Image URL

3. Button will show:
   - `⏳ Sending...` (while sending)
   - `✅ SMS Sent!` (on success)
   - `❌ Failed` (on error)

## 📱 SMS Configuration (Optional)

### Demo Mode (Default)
- Works out of the box
- Logs SMS to console
- No email setup required

### Real SMS (Email-to-SMS Gateway)

To send actual SMS, configure email credentials:

1. **Set Environment Variables**:
   ```bash
   export SENDER_EMAIL="your_email@gmail.com"
   export SENDER_PASSWORD="your_app_password"
   export SMTP_SERVER="smtp.gmail.com"
   export SMTP_PORT="587"
   ```

2. **For Gmail**:
   - Enable 2-Factor Authentication
   - Generate App Password: https://support.google.com/accounts/answer/185833
   - Use the app password (not your regular password)

3. **Restart Flask Server**:
   ```bash
   python3 app.py
   ```

### How Email-to-SMS Works

- Converts phone number to email format
- Example: `+917010060078` → `7010060078@jio.com`
- Sends email via SMTP
- Carrier converts email to SMS

**Supported Carriers** (automatically detected):
- Jio
- Airtel
- Vodafone
- Idea
- BSNL
- Reliance
- Tata

## 🎯 Features

### Admin Dashboard Features:
- ✅ Real-time log updates
- ✅ Image display (reported + matched)
- ✅ Match confidence scores
- ✅ Location with Google Maps links
- ✅ Reporter contact information
- ✅ Auto-refresh every 8 seconds
- ✅ Manual refresh button

### SMS Features:
- ✅ One-click SMS sending
- ✅ Includes all match details
- ✅ Google Maps location link
- ✅ Image URL in message
- ✅ Reporter contact info
- ✅ Works in demo mode (no setup)

## 🔍 Testing

### Test Admin Dashboard:

1. Submit a found person from mobile app
2. Open `/admin` in browser
3. You should see:
   - Reported image
   - Matched images (if any)
   - SMS button (if matches found)

### Test SMS:

1. Click "Send SMS" button
2. Check Flask terminal for:
   ```
   📱 [DEMO MODE] SMS would be sent:
      To: +917010060078
      From: +918248708548
      Message: 🔔 MATCH FOUND!...
   ```

## 📝 SMS Message Format

The SMS includes:
```
🔔 MATCH FOUND!

Missing Person Match Found
Confidence: 79.1%

📍 Location:
https://www.google.com/maps?q=10.82647,77.06046

👤 Found by: Reporter Name
📞 Reporter Contact: +1234567890

🖼️ Image: http://your-server.com/static/uploads/...

Please verify and contact authorities if confirmed.
```

## 🛠️ Troubleshooting

### Admin page not loading?
- Check Flask server is running
- Verify route: `http://localhost:5000/admin`
- Check browser console for errors

### Images not showing?
- Verify image paths in terminal logs
- Check `static/uploads/` and `static/database_images/` folders
- Ensure Flask can serve static files

### SMS button not working?
- Check browser console for JavaScript errors
- Verify `/api/send-sms` endpoint is accessible
- Check Flask terminal for error messages

### Want to change SMS recipient?
- Edit `admin.html` line 171:
  ```javascript
  smsButton.innerHTML = '📱 Send SMS to +91XXXXXXXXXX';
  ```
- Edit `admin.html` line 207:
  ```javascript
  to_phone: '+91XXXXXXXXXX',
  ```

---

**Everything is ready! Just restart Flask and visit `/admin`** 🚀

