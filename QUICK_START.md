# 🚀 Complete Setup & Run Instructions

## ⚡ **TL;DR - Quick Start (5 minutes)**

### **Step 1: Start Backend Server**

#### **Linux/Mac:**
```bash
cd /home/ajayprasath/Music/Missing_person_detection
bash run_server.sh
```

#### **Windows:**
```cmd
cd C:\path\to\Missing_person_detection
run_server.bat
```

**Expected output:**
```
🚀 Missing Person Finder is starting...
📍 Server running at: http://localhost:5000
```

✅ **Server is now ready!**

---

### **Step 2: Find Your Server IP**

#### **Linux/Mac:**
```bash
ifconfig
```
Look for `inet` address like `192.168.1.100` or `10.0.x.x`

#### **Windows:**
```cmd
ipconfig
```
Look for `IPv4 Address` like `192.168.1.100`

💾 **Copy this IP - you'll need it next!**

---

### **Step 3: Update Android App**

1. Open Android Studio
2. Open project: `/home/ajayprasath/Music/Missing_person_detection/android_app`
3. Navigate to file:
   ```
   app/src/main/java/com/society/foundperson/api/RetrofitClient.kt
   ```
4. **Find this line (line ~11):**
   ```kotlin
   private const val BASE_URL = "http://192.168.1.100:5000/"
   ```
5. **Replace `192.168.1.100` with YOUR IP from Step 2**

   Example if your IP is `192.168.0.50`:
   ```kotlin
   private const val BASE_URL = "http://192.168.0.50:5000/"
   ```

6. **Save the file** (Ctrl+S / Cmd+S)

---

### **Step 4: Build & Run Android App**

In Android Studio:

1. Click **Sync Now** (if prompted)
2. Click **Build → Make Project** (wait for completion)
3. Click **Run → Run 'app'** (or press Shift+F10)
4. Select your device/emulator
5. App launches! ✅

---

### **Step 5: Test the App**

In the Android app:

1. **Enter your name** (e.g., "Test User")
2. **Enter contact** (e.g., "test@example.com")
3. Tap **📷 Camera** (take photo) or **📁 Pick Photo** (select from gallery)
4. Tap **📍 Get Current Location** (gets GPS)
5. Tap **✅ Report Found Person** (uploads)

**Check your server terminal** - You should see:
```
================================================================================
🔔 FOUND PERSON REPORT - ANDROID APP
================================================================================
📱 Reporter: Test User
📞 Contact: test@example.com
📍 Location: Latitude 37.7749, Longitude -122.4194
...
```

✅ **Success! App is working!**

---

## 📱 **Using Android Emulator (No Real Device Needed)**

If you don't have an Android phone:

1. In Android Studio: **Tools → Device Manager → Create Device**
2. Choose any device (e.g., Pixel 5)
3. Click **Run → Run 'app'**
4. Select the emulator
5. **Use emulator's mock location:**
   - **Extended Controls** (three dots) → **Location**
   - Enter any coordinates
   - Click **Set Location**

---

## 🔧 **Special Cases**

### **Using Same Computer for Server & Android Emulator**

```kotlin
// Use this special IP for emulator
private const val BASE_URL = "http://10.0.2.2:5000/"
```

This IP is Android emulator's special address for the host machine.

---

### **Using Real Phone on Same WiFi**

1. Ensure phone is on same WiFi as server computer
2. Use your server's local IP (e.g., `192.168.1.100`)
3. Ensure firewall allows port 5000 traffic

---

## 📊 **Project Structure**

```
Missing_person_detection/
├── app.py                          # Main Flask app (UPDATED with /api/report-found)
├── face_recognition.py             # Face matching
├── email_sender.py                 # Notifications
├── missing_persons.db              # SQLite database
├── run_server.sh                   # Linux/Mac startup script (NEW)
├── run_server.bat                  # Windows startup script (NEW)
├── ANDROID_SETUP_GUIDE.md          # Detailed Android guide (NEW)
├── android_app/                    # Android project (NEW)
│   ├── app/
│   │   ├── build.gradle            # Dependencies
│   │   ├── src/
│   │   │   ├── main/
│   │   │   │   ├── java/com/society/foundperson/
│   │   │   │   │   ├── MainActivity.kt         # Main screen
│   │   │   │   │   └── api/
│   │   │   │   │       ├── ApiService.kt       # HTTP client
│   │   │   │   │       └── RetrofitClient.kt   # Server config
│   │   │   │   ├── res/
│   │   │   │   │   ├── layout/
│   │   │   │   │   │   └── activity_main.xml   # UI layout
│   │   │   │   │   ├── values/
│   │   │   │   │   │   ├── strings.xml
│   │   │   │   │   │   ├── colors.xml
│   │   │   │   │   │   └── themes.xml
│   │   │   │   │   └── xml/
│   │   │   │   │       └── file_paths.xml
│   │   │   │   └── AndroidManifest.xml
│   ├── build.gradle
│   ├── settings.gradle
│   └── gradle.properties
├── static/
│   ├── uploads/                    # Uploaded found person photos
│   ├── database_images/            # Missing person database
│   └── css/
└── templates/
    └── index.html                  # Web interface (unchanged)
```

---

## 🎯 **Feature Summary**

### **Backend (Flask) - Unchanged + New Endpoint:**

| Feature | Status |
|---------|--------|
| Web interface for reporting missing persons | ✅ Works as before |
| Face recognition database | ✅ Works as before |
| Email notifications | ✅ Works as before |
| **New: `/api/report-found` endpoint** | ✅ **NEW** |
| **Terminal output of matches** | ✅ **NEW** |

### **Android App - All New:**

| Feature | Status |
|---------|--------|
| Photo capture from camera | ✅ NEW |
| Photo selection from gallery | ✅ NEW |
| GPS location tracking | ✅ NEW |
| Multipart image upload | ✅ NEW |
| Display server matches | ✅ NEW |
| Permissions handling | ✅ NEW |
| Network connectivity | ✅ NEW |

---

## 🆘 **Troubleshooting**

| Problem | Solution |
|---------|----------|
| "Connection refused" | Update IP in `RetrofitClient.kt` to match your server IP |
| "Unknown host" | Check BASE_URL has `http://` prefix |
| App crashes on startup | Run `./gradlew clean && ./gradlew build` |
| No location permission | Grant permission when app prompts |
| Server says "No image" | Ensure you clicked photo/pick before uploading |
| Matches don't show in terminal | Check Flask server is actually running |
| Image upload fails | Verify `static/uploads/` folder exists and is writable |

---

## 📝 **Code Changes Summary**

### **What was ADDED to `app.py`:**
- New route: `@app.route('/api/report-found', methods=['POST'])`
- Accepts: image file, latitude, longitude, reporter name, contact
- Returns: JSON with matches count and match details
- **Prints ALL MATCHES to terminal in real-time** ✨

### **What was NOT CHANGED:**
- ✅ Web interface (`templates/index.html`)
- ✅ Existing API endpoints (`/api/report-missing`, `/api/missing-persons`, etc.)
- ✅ Database schema
- ✅ Face recognition logic
- ✅ Email notifications

---

## ✨ **Next Steps (Optional Enhancements)**

1. **Add Database Storage:** Save found person reports to database
2. **Add Email Alerts:** Notify relevant authorities of found person
3. **Add Analytics Dashboard:** View all found person reports
4. **Add Match History:** Store confidence scores and timestamps
5. **Add User Authentication:** Secure the endpoint with API keys

---

## 📞 **Common Questions**

**Q: Can I run server and app on different computers?**
A: Yes! Update the IP to the server computer's local IP.

**Q: Does it work on the internet?**
A: Not yet - this is local network only. For internet, you need:
   - Public IP or domain
   - HTTPS certificate
   - Security authentication

**Q: Can I modify the UI?**
A: Yes! Edit `android_app/app/src/main/res/layout/activity_main.xml`

**Q: How do I add more database images?**
A: Add images to `static/database_images/` folder

**Q: Do I need to rebuild the app after changing IP?**
A: Yes. After changing `RetrofitClient.kt`, rebuild with `./gradlew build`

---

## 🎉 **You're All Set!**

Everything is ready to use. Start with **Step 1** above and follow through. The system works by:

1. **Society member sees a found person** → Takes photo with Android app
2. **App sends photo + location to server** → Flask processes it
3. **Server searches face database** → Face recognition matches
4. **Matches printed to terminal** → Society member/admin can see immediately
5. **App shows success message** → Confirms to user

---

## 📞 **Support**

If something breaks:
1. Check terminal output (most detailed info)
2. Verify IP address is correct
3. Ensure Flask is running
4. Check Android Studio Logcat
5. Read `ANDROID_SETUP_GUIDE.md` for detailed help

**Happy hunting! 🔍**
