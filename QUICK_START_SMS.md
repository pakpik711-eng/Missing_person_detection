# Quick Start Guide - SMS Notifications

## ✅ Prerequisites Completed
- ✅ Twilio installed (`pip install twilio`)
- ✅ Credentials configured in `sms_sender.py`

## 🚀 How to Run the Complete System

### Step 1: Start the Flask Backend Server

Open **Terminal 1** and run:

```bash
cd /home/ajayprasath/Music/Missing_person_detection
python3 app.py
```

You should see:
```
🚀 Missing Person Finder is starting...
📍 Server running at: http://0.0.0.0:5000 (use your LAN IP on devices)
```

**Keep this terminal open!** This is your backend server.

### Step 2: Start the React Native Mobile App

Open **Terminal 2** and run:

```bash
cd /home/ajayprasath/Music/Missing_person_detection/society-reporter
npm start
```

Then:
- Press `w` for web preview, OR
- Scan QR code with Expo Go app on your phone

**Keep this terminal open too!**

### Step 3: Test the Complete Flow

#### A. Register a Missing Person (Web App)

1. Open browser: `http://localhost:5000` (or your LAN IP)
2. Go to **"Report Missing"** tab
3. Fill in:
   - Name: "John Doe"
   - Age: 25
   - Gender: Male
   - Last Seen: "Central Park"
   - Contact: **Your phone number** (e.g., +919876543210) - **IMPORTANT: Use your real phone number to receive SMS**
   - Upload a clear photo
4. Click **"Submit Report"**

✅ The image is saved and copied to database for matching.

#### B. Report a Found Person (Mobile App)

1. Open the Society Reporter app on your phone
2. Fill in:
   - **Server address**: `http://<your-computer-ip>:5000` (e.g., `http://172.16.147.131:5000`)
   - Your name and contact
3. Tap **"Select photo from gallery"** - Choose the **same person's photo** (or similar)
4. Tap **"Get current location"** - Grant permission
5. Tap **"Upload & Notify"**

### Step 4: Watch the Magic Happen! ✨

**In Terminal 1 (Flask server)**, you'll see:
```
================================================================================
🔔 FOUND PERSON REPORT - ANDROID APP
================================================================================
📱 Reporter: [Your name]
📞 Contact: [Your contact]
📍 Location: Latitude X, Longitude Y
✅ 1 MATCH(ES) FOUND:
  Match #1
    Path: static/database_images/John_Doe_20251119_123456.jpg
    Confidence: 95.23%
================================================================================
📱 SMS sent to +919876543210 for missing person: John Doe
📱 SMS notifications sent: 1/1
```

**On your phone**, you'll receive an SMS with:
- 🔔 Alert message about the match
- 📍 Google Maps link to the location
- 🖼️ Image of the found person (MMS)
- 👤 Reporter contact details
- 📊 Match confidence

## 🎯 Complete Workflow Summary

```
1. Person A reports missing person via WEB APP
   └─> Image saved to database_images/ for matching

2. Person B finds someone via MOBILE APP
   └─> Uploads photo + location

3. AI Face Recognition runs
   └─> Finds matches in database

4. SMS automatically sent to Person A
   └─> Includes found person image, location, contact details
```

## 🔧 Troubleshooting

### SMS Not Sending?

1. **Check Twilio credentials** in `sms_sender.py` are correct
2. **Verify phone number format**: Must include country code (e.g., +91 for India)
3. **Check Terminal 1** for error messages
4. **Test Twilio account**: Make sure your Twilio account has credits

### No Matches Found?

- Ensure the found person photo is similar to the missing person photo
- Check that missing person was reported first (image in database_images/)
- Verify face recognition is working (check terminal output)

### Image Not Sending in SMS?

- MMS requires the image URL to be publicly accessible
- For local testing, the image URL might not work
- SMS text will still be sent, but image may not appear
- Solution: Deploy server publicly or use a file sharing service

## 📱 Testing Tips

1. **Use your own phone number** in the "Contact" field when reporting missing person
2. **Use clear, front-facing photos** for better matching
3. **Test with the same photo** first to ensure matching works
4. **Check Terminal 1** for detailed logs of SMS sending

## 🎉 Success Indicators

✅ Flask server running without errors  
✅ Mobile app connects to server  
✅ Face recognition finds matches  
✅ SMS sent successfully (check your phone!)  
✅ Terminal shows "SMS sent to..." message  

---

**Ready to test?** Follow the steps above and watch the SMS arrive on your phone! 📱✨

