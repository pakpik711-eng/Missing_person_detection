# Missing Person Finder - Android App Setup Guide

## 📱 Android App Features (Society Members)
- **Photo Upload**: Pick from gallery or capture with camera
- **Location Tracking**: Get current GPS location automatically
- **Face Recognition**: Automatic matching with missing person database
- **Real-time Feedback**: See matches printed on server terminal
- **Simple Interface**: Single-screen app for ease of use

---

## 🚀 Quick Start Guide

### **Part 1: Backend Setup (Flask Server)**

#### Prerequisites
- Python 3.8+
- pip package manager

#### Step 1: Install Dependencies
```bash
cd /home/ajayprasath/Music/Missing_person_detection
pip install flask flask-cors sqlite3 keras-facenet pillow numpy
```

#### Step 2: Update Configuration
Edit `app.py` and ensure these paths exist:
- `static/uploads/` - for uploaded images
- `static/database_images/` - for face recognition database

#### Step 3: Start Flask Server
```bash
python app.py
```

**Expected Output:**
```
🚀 Missing Person Finder is starting...
📍 Server running at: http://localhost:5000
```

### **Part 2: Android App Setup**

#### Prerequisites
- Android Studio (latest version)
- Android SDK 24+
- Gradle 7.4+

#### Step 1: Open Android Project
```bash
# From your IDE
File → Open → /home/ajayprasath/Music/Missing_person_detection/android_app
```

#### Step 2: **IMPORTANT - Update Server IP**

⚠️ **YOU MUST DO THIS**

Open: `android_app/app/src/main/java/com/society/foundperson/api/RetrofitClient.kt`

Find this line:
```kotlin
private const val BASE_URL = "http://192.168.1.100:5000/"
```

**Replace `192.168.1.100` with your actual server IP:**

**How to find your server IP:**
```bash
# On your server machine
ifconfig  # Linux/Mac
ipconfig  # Windows

# Look for IPv4 Address like 192.168.x.x or 10.0.x.x
```

**For Android Emulator:**
```kotlin
private const val BASE_URL = "http://10.0.2.2:5000/"  // Special IP for emulator
```

#### Step 3: Sync and Build
1. Click **Sync Now** when prompted
2. Click **Build → Make Project**
3. Wait for build to complete

#### Step 4: Run on Device/Emulator
```bash
# In Android Studio
Run → Run 'app'

# Or via terminal
./gradlew installDebug
```

---

## 📋 Testing the Full Flow

### Test Scenario 1: Using Android Emulator + Local Server

**Terminal 1 - Start Flask:**
```bash
cd /home/ajayprasath/Music/Missing_person_detection
python app.py
```

**Terminal 2 - Open Android Emulator:**
```bash
# In Android Studio, click Run → Run 'app'
# Or use AVD Manager
```

**In Android App:**
1. Enter your name (e.g., "John Doe")
2. Enter contact (e.g., "john@example.com")
3. Tap **📷 Camera** to take a photo or **📁 Pick Photo** to select one
4. Tap **📍 Get Current Location** (emulator uses mock location)
5. Tap **✅ Report Found Person**
6. **Check Terminal 1** - You'll see:
```
================================================================================
🔔 FOUND PERSON REPORT - ANDROID APP
================================================================================
📱 Reporter: John Doe
📞 Contact: john@example.com
📍 Location: Latitude 37.7749, Longitude -122.4194
🖼️  Photo saved: static/uploads/found_person_20251118_154023.jpg
⏰ Time: 2025-11-18 15:40:23

✅ 1 MATCH(ES) FOUND:
--------------------------------------------------------------------------------

  Match #1
    Path: static/database_images/person1.jpg
    Confidence: 85.45%
--------------------------------------------------------------------------------
================================================================================
```

### Test Scenario 2: Using Real Android Device

**Prerequisites:**
- Android phone on same WiFi network as your server
- USB debugging enabled

**Steps:**
1. Find your server machine's local IP:
```bash
ifconfig  # Linux/Mac
# or
ipconfig  # Windows
```

2. Update `RetrofitClient.kt` with actual IP (e.g., `http://192.168.1.5:5000/`)

3. Connect phone via USB to Android Studio

4. Run the app

5. Give permissions when prompted:
   - Camera
   - Location
   - File Storage

---

## 🔧 Troubleshooting

### Issue 1: "Connection refused" Error
**Solution:**
- Check Flask is running: `python app.py` should show "Server running at..."
- Update server IP in `RetrofitClient.kt`
- Ensure both devices are on same WiFi

### Issue 2: "Permission Denied" in Android
**Solution:**
- Grant permissions when app prompts
- Go to Settings → Apps → Found Person → Permissions
- Enable Camera, Location, Storage

### Issue 3: Location shows "Location not set"
**Solution:**
- Click **📍 Get Current Location** button
- For emulator: Android Studio → Extended Controls → Location tab

### Issue 4: Image not uploading
**Solution:**
- Ensure photo is selected (preview shows)
- Check file size (must be < 10MB)
- Verify `static/uploads/` folder exists

### Issue 5: App crashes on startup
**Solution:**
```bash
# In Android Studio terminal
./gradlew clean
./gradlew build
```

---

## 📱 App Permissions Required

The app needs these permissions (click Allow):
1. **CAMERA** - To capture photos
2. **ACCESS_FINE_LOCATION** - To get GPS coordinates
3. **READ_EXTERNAL_STORAGE** - To pick photos from gallery

---

## 🎯 Server Endpoint Details

### `/api/report-found` (POST)

**Request:**
```
POST /api/report-found
Content-Type: multipart/form-data

image: [binary file]
lat: 37.7749
lon: -122.4194
reporter_name: John Doe
reporter_contact: john@example.com
```

**Response Success:**
```json
{
  "success": true,
  "message": "Found person reported successfully",
  "matches_found": 2,
  "matches": [
    {
      "path": "static/database_images/person1.jpg",
      "confidence": 0.8545
    }
  ]
}
```

**Response Error:**
```json
{
  "error": "No image provided"
}
```

---

## 📊 Database Integration

The app automatically:
1. Uploads image to `static/uploads/`
2. Runs FaceNet face recognition
3. Searches `static/database_images/`
4. **Prints ALL MATCHES to server terminal** (visible in real-time)
5. Returns JSON response to app

---

## 🔒 Security Notes

⚠️ **For Production Use:**
1. Use HTTPS instead of HTTP
2. Add API authentication (token-based)
3. Implement rate limiting
4. Validate image size limits
5. Add user authentication

**For Now (Development):**
- Using HTTP on local network is fine
- No authentication required

---

## 📞 Support

If you have issues:
1. Check terminal output on server
2. Check Android Studio Logcat
3. Verify IP addresses match
4. Ensure Flask is running
5. Check file permissions

---

## ✅ Verification Checklist

Before running:
- [ ] Flask dependencies installed
- [ ] Android SDK 24+ installed
- [ ] Server IP updated in RetrofitClient.kt
- [ ] Database folder (`static/database_images/`) has sample images
- [ ] Gradle build succeeds
- [ ] Flask server starts without errors
- [ ] Android app installs successfully

---

## 🎉 Success!

When working correctly:
1. App launches with clean UI
2. Can take/pick photos
3. Gets current location when clicked
4. Uploads to server successfully
5. **Matches print to Flask terminal in real-time**
6. App shows success message

**Happy testing!** 🚀
