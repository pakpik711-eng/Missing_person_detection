# 🚀 Found Person - React Native App

A cross-platform React Native mobile app for society members to report found persons with GPS location and real-time face recognition.

## ✨ Features

- **Photo Capture**: Take photos with camera or pick from gallery
- **GPS Location**: Automatic current location tracking
- **Face Recognition**: Real-time matching with missing person database
- **Cross-Platform**: Works on iOS and Android (plus Expo Go for quick testing)
- **Material Design**: Beautiful, modern UI
- **Permission Handling**: Secure automatic permission requests

## 🛠️ Tech Stack

- **Framework**: React Native (Expo)
- **Language**: JavaScript/TypeScript
- **Location**: expo-location
- **Image Picker**: expo-image-picker
- **HTTP Client**: axios
- **Styling**: React Native StyleSheet

## 📱 Supported Platforms

- ✅ Android (Native or Emulator)
- ✅ iOS (Native or Simulator - requires macOS for build)
- ✅ Web (via Expo)
- ✅ Expo Go App (instant testing on physical device)

## 📦 Installation & Setup

### Prerequisites

- Node.js 18+ and npm
- Expo CLI (installed automatically)

### Step 1: Navigate to Project

```bash
cd found_person_app
```

### Step 2: Install Dependencies

Dependencies are already installed, but if you need to reinstall:

```bash
npm install
```

### Step 3: Update Server IP

**IMPORTANT!** Edit the file: `app/index.tsx`

Find line with `setServerIP`:
```javascript
const [serverIP, setServerIP] = useState('192.168.0.50');
```

Replace `192.168.0.50` with your actual server IP.

## 🚀 Running the App

### Option 1: Expo Go (Easiest - No Build Required)

```bash
npm start
```

Then:
1. Download **Expo Go** app on your phone (iOS App Store or Google Play)
2. Scan the QR code shown in terminal
3. App loads instantly!

### Option 2: Android Emulator/Device

```bash
npm run android
```

### Option 3: iOS Simulator (macOS only)

```bash
npm run ios
```

### Option 4: Web Browser

```bash
npm run web
```

## 📖 How to Use the App

1. **Start Flask Backend** (in separate terminal):
   ```bash
   cd /home/ajayprasath/Music/Missing_person_detection
   bash run_server.sh
   ```

2. **Start React Native App**:
   ```bash
   cd found_person_app
   npm start
   ```

3. **Scan QR Code** with Expo Go app (or run native)

4. **Fill the Form**:
   - Enter your name
   - Enter your contact info
   - Tap 📷 Camera or 📁 Pick Photo
   - Tap 📍 Get Current Location
   - Tap ✅ Report Found Person

5. **Check Server Terminal**:
   - See formatted match output with confidence scores

## 📁 Project Structure

```
found_person_app/
├── app/
│   └── index.tsx          # Main app component
├── assets/                # Images and icons
├── package.json           # Dependencies
├── app.json               # Expo configuration
└── tsconfig.json          # TypeScript config
```

## ⚙️ Configuration

### Update Server IP

File: `app/index.tsx` (line ~45)

```javascript
const [serverIP, setServerIP] = useState('YOUR_IP_HERE');
```

Replace `YOUR_IP_HERE` with your server's local IP (e.g., `192.168.0.50`)

### Network Timeout

In `uploadFoundPerson()` function:
```javascript
timeout: 30000, // milliseconds
```

## 🔒 Permissions Required

The app requests:
- 📷 **CAMERA** - For photo capture
- 📍 **LOCATION** - For GPS coordinates
- 📁 **MEDIA_LIBRARY** - For gallery access

Tap **Allow** when prompted.

## 🔄 Data Flow

```
User fills form in app
    ↓
Takes/picks photo
    ↓
Gets GPS location
    ↓
Taps "Report Found Person"
    ↓
App uploads to: POST /api/report-found
    ↓
Flask Server runs face recognition
    ↓
Prints matches to terminal
    ↓
App shows: "✅ Success! X matches found!"
```

## 🆘 Troubleshooting

### "Connection refused" Error
- Check if Flask server is running
- Verify server IP in the app
- Ensure both devices on same WiFi

### "Unknown host" Error
- Check server IP has `http://` prefix
- Verify IP format (e.g., `192.168.0.50`)
- Check port is `:5000`

### App Won't Start
```bash
# Clear cache
npm start -- --clear

# Full reset
rm -rf node_modules package-lock.json
npm install
npm start
```

### Permissions Not Requested
- Manually grant in device settings
- Settings → Apps → Found Person → Permissions

### No Location Data
- Grant location permission
- Check location services enabled on device
- For emulator, set mock location

### Upload Fails
- Ensure image is selected (preview shows)
- Check Flask server is running
- Verify network connectivity
- Check file size < 10MB

## 📊 API Endpoint

### Backend: POST /api/report-found

**Request** (multipart/form-data):
```
image: [JPEG file]
lat: 37.7749
lon: -122.4194
reporter_name: "John Doe"
reporter_contact: "john@example.com"
```

**Success Response**:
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

## 🔧 Development

### Add Debugging

Add to `uploadFoundPerson()`:
```javascript
console.log('Upload data:', formData);
```

### View Logs

In terminal while app is running:
```bash
npm start
# Logs appear here automatically
```

In Expo Go app, shake phone to open menu → View logs

## 📦 Building for Release

### Android APK

```bash
npm install -g eas-cli
eas build --platform android
```

### iOS IPA

```bash
npm install -g eas-cli
eas build --platform ios
```

## 🌐 For Production

1. **Add HTTPS**
2. **Add API Authentication**
3. **Implement Rate Limiting**
4. **Add User Authentication**
5. **Validate Image Sizes**

## 📞 Support

### For Setup Issues
- Check this README first
- Check ../START_HERE.md
- Check ../QUICK_START.md

### For Code Issues
- Check React Native docs: https://reactnative.dev
- Check Expo docs: https://docs.expo.dev
- Check axios docs: https://axios-http.com

## 🎉 Success Indicators

✅ App loads without crashing
✅ Can take/pick photos
✅ Can get location
✅ Upload succeeds
✅ Server terminal shows matches
✅ App shows success message

## 📝 Next Steps

1. Update server IP in `app/index.tsx`
2. Start Flask server
3. Run `npm start`
4. Scan QR code with Expo Go
5. Test the app!

---

**Status: ✅ Ready to Use**

No Android Studio required. Just Node.js and Expo!
