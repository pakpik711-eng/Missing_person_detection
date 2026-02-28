# 🎯 Step-by-Step Visual Guide

## **Phase 1: Backend Setup (2 minutes)**

### Step 1️⃣: Open Terminal
```bash
cd /home/ajayprasath/Music/Missing_person_detection
```

### Step 2️⃣: Find Your IP Address

**Linux/Mac:**
```bash
ifconfig | grep inet
```

**Windows:**
```cmd
ipconfig
```

Look for line like:
```
inet 192.168.1.100  ← COPY THIS
```

📝 **Write down your IP:** `________________`

### Step 3️⃣: Start Server

**Linux/Mac:**
```bash
bash run_server.sh
```

**Windows:**
```cmd
run_server.bat
```

Wait for:
```
🚀 Missing Person Finder is starting...
📍 Server running at: http://localhost:5000
```

✅ **Server is ready!** Keep this terminal open.

---

## **Phase 2: Android App Setup (3 minutes)**

### Step 4️⃣: Open Android Studio

File → Open → `/home/ajayprasath/Music/Missing_person_detection/android_app`

### Step 5️⃣: ⚠️ **CRITICAL** - Update Server IP

**Navigate to:**
```
app/src/main/java/com/society/foundperson/api/RetrofitClient.kt
```

**Find line 11:**
```kotlin
private const val BASE_URL = "http://192.168.1.100:5000/"
                                   ↑ CHANGE THIS
```

**Replace with YOUR IP from Step 2:**

Example: If your IP is `192.168.0.50`:
```kotlin
private const val BASE_URL = "http://192.168.0.50:5000/"
```

**For Emulator ONLY:**
```kotlin
private const val BASE_URL = "http://10.0.2.2:5000/"
```

**Save:** Ctrl+S (Windows/Linux) or Cmd+S (Mac)

### Step 6️⃣: Build Project

In Android Studio menu:
```
Build → Make Project
```

Wait for ✅ "Build successful"

### Step 7️⃣: Run App

```
Run → Run 'app'
```

Select device (emulator or real phone) → OK

Wait for app to launch...

---

## **Phase 3: Test the App (3 minutes)**

### Step 8️⃣: Use the Android App

**In the app screen:**

1. **Enter Name**
   ```
   📝 Your Name: "Test User"
   ```

2. **Enter Contact**
   ```
   📱 Contact: "test@example.com"
   ```

3. **Add Photo**
   ```
   Click: 📷 Camera  OR  📁 Pick Photo
   Take/Select a photo
   See preview appear
   ```

4. **Get Location**
   ```
   Click: 📍 Get Current Location
   Wait 2 seconds
   See: "📍 Lat: 37.7749, Lon: -122.4194"
   ```

5. **Submit Report**
   ```
   Click: ✅ Report Found Person
   Loading... (wait 3-5 seconds)
   See: "Success! X match(es) found!"
   ```

### Step 9️⃣: Check Server Terminal

Look at **Terminal from Step 3** and you'll see:

```
================================================================================
🔔 FOUND PERSON REPORT - ANDROID APP
================================================================================
📱 Reporter: Test User
📞 Contact: test@example.com
📍 Location: Latitude 37.7749, Longitude -122.4194
🖼️  Photo saved: static/uploads/found_person_20251118_154023.jpg
⏰ Time: 2025-11-18 15:40:23

✅ 2 MATCH(ES) FOUND:
--------------------------------------------------------------------------------

  Match #1
    Path: static/database_images/person1.jpg
    Confidence: 85.45%

  Match #2
    Path: static/database_images/person2.jpg
    Confidence: 78.23%
--------------------------------------------------------------------------------
================================================================================
```

✅ **SUCCESS!** Everything is working!

---

## 🎨 Visual UI Flow

```
┌─────────────────────────────────────┐
│   FOUND PERSON REPORT APP           │
│                                     │
│  Your Name *                        │
│  [___________________]              │
│                                     │
│  Contact (Email/Phone) *            │
│  [___________________]              │
│                                     │
│  Photo *                            │
│  ┌─────────────────────────────┐   │
│  │                             │   │
│  │    [📷 Camera] [📁 Pick]    │   │
│  │                             │   │
│  │  (preview appears here)     │   │
│  │                             │   │
│  └─────────────────────────────┘   │
│                                     │
│  Location *                         │
│  📍 Lat: 37.7749, Lon: -122.4194   │
│  [📍 Get Current Location]          │
│                                     │
│  [✅ Report Found Person]           │
│                                     │
└─────────────────────────────────────┘
```

---

## 📊 Data Flow Diagram

```
┌──────────────┐
│  Android App │
└──────┬───────┘
       │ 1. User fills form
       │ 2. User takes photo
       │ 3. Gets GPS location
       │
       ↓
┌──────────────────────────────────┐
│ POST /api/report-found           │
│  - image: [JPEG]                 │
│  - lat: 37.7749                  │
│  - lon: -122.4194                │
│  - reporter_name: "Test User"    │
│  - reporter_contact: "test@..."  │
└──────┬───────────────────────────┘
       │ HTTP Request
       ↓
┌──────────────────────────────────┐
│   Flask Server (app.py)          │
│                                  │
│ 1. Receive & validate            │
│ 2. Save image                    │
│ 3. Run FaceNet recognition       │
│ 4. Match with database           │
│ 5. Print matches to TERMINAL ✅  │
└──────┬───────────────────────────┘
       │ HTTP Response
       ↓
┌──────────────────────────────────┐
│ Response JSON:                   │
│ {                                │
│   "success": true,               │
│   "matches_found": 2,            │
│   "matches": [...]               │
│ }                                │
└──────┬───────────────────────────┘
       │
       ↓
┌──────────────────────────────────┐
│   Android App Shows:             │
│                                  │
│  ✅ Success!                      │
│                                  │
│  2 match(es) found!              │
│                                  │
│  Matches printed to terminal.    │
└──────────────────────────────────┘
```

---

## 🆘 Quick Troubleshooting

### Problem: "Connection refused"
```
❌ Error: Connection refused
```

**Solution:**
1. Check IP in RetrofitClient.kt
2. Verify Flask server is running
3. Both on same WiFi? ✓

### Problem: "Unknown host"
```
❌ Error: Unknown host exception
```

**Solution:**
1. Verify URL has `http://` prefix
2. Check IP address format: `192.168.x.x` ✓
3. Check port: `:5000` ✓

### Problem: App crashes
```
❌ App stopped unexpectedly
```

**Solution:**
```bash
./gradlew clean
./gradlew build
```

### Problem: Location permission
```
❌ Location permission required
```

**Solution:**
- Allow permission when app asks
- Check Settings → Apps → Permissions

### Problem: No matches showing
```
❌ No matches found
```

**Possible causes:**
- No images in `static/database_images/`
- Face not detected in photo
- Face not similar enough

---

## ✅ Final Checklist

Before you say "Done!":

- [ ] Server IP updated in RetrofitClient.kt
- [ ] Android app builds successfully
- [ ] App launches without crashing
- [ ] Can take/pick photo
- [ ] Can get location
- [ ] Upload succeeds
- [ ] Server terminal shows match output
- [ ] App shows success message

---

## 🎉 Celebration Points

✅ When you see matches printed to terminal → **SUCCESS!**

```
✅ 1 MATCH(ES) FOUND:
  Match #1
    Path: static/database_images/person1.jpg
    Confidence: 85.45%
```

---

## 📞 Need Help?

| Issue | Location to Check |
|-------|------------------|
| IP not working | `RetrofitClient.kt` line 11 |
| App won't build | Run `./gradlew clean` |
| Server won't start | Run `bash run_server.sh` or `run_server.bat` |
| No location | Grant permission in settings |
| No photo upload | Select photo first |

---

## 🎯 Next Steps After Success

1. **Test with Real Photos** - Use actual person images
2. **Add to Database** - Put images in `static/database_images/`
3. **Test with Multiple Photos** - See multiple matches
4. **Monitor Confidence** - Check match accuracy
5. **Integrate Notifications** - Optional email alerts

---

**You're all set! Start with Step 1 and work through sequentially.** 🚀
