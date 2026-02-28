# Found Person - Android App

A mobile application for society members to report found persons with GPS location and real-time face recognition matching.

## 🎯 Features

- **Photo Capture**: Take photos with camera or pick from gallery
- **GPS Location**: Automatic current location tracking
- **Face Recognition**: Real-time matching with missing person database
- **Terminal Alerts**: Matches printed to server console instantly
- **Material Design**: Beautiful, intuitive UI
- **Permission Handling**: Secure permission requests

## 📱 Screenshots

- Clean single-screen interface
- Image preview after selection
- Location display with coordinates
- Loading states during upload
- Success/error dialogs

## 🛠️ Tech Stack

- **Language**: Kotlin
- **Framework**: Android (API 24+)
- **Networking**: Retrofit2 + OkHttp
- **Location**: Google Play Services
- **Async**: Kotlin Coroutines
- **Build**: Gradle 7.4+

## 📦 Dependencies

```gradle
// AndroidX
androidx.appcompat:appcompat:1.6.1
androidx.constraintlayout:constraintlayout:2.1.4
androidx.activity:activity-ktx:1.7.2
androidx.lifecycle:lifecycle-runtime-ktx:2.6.1

// Material Design
com.google.android.material:material:1.9.0

// Networking
com.squareup.retrofit2:retrofit:2.9.0
com.squareup.okhttp3:okhttp:4.11.0

// Location Services
com.google.android.gms:play-services-location:21.0.1

// Coroutines
org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.1
```

## 🚀 Quick Start

### Prerequisites
- Android Studio (latest)
- Android SDK 24+
- Gradle 7.4+

### Installation

1. **Clone/Open Project**
   ```bash
   cd android_app
   ```

2. **Update Server IP** ⚠️ IMPORTANT
   ```kotlin
   // File: app/src/main/java/com/society/foundperson/api/RetrofitClient.kt
   private const val BASE_URL = "http://YOUR_SERVER_IP:5000/"
   ```

3. **Sync Gradle**
   ```bash
   ./gradlew sync
   ```

4. **Build Project**
   ```bash
   ./gradlew build
   ```

5. **Run App**
   ```bash
   ./gradlew installDebug
   ```
   Or in Android Studio: `Run → Run 'app'`

## 📋 Usage

1. **Fill Information**
   - Enter your name
   - Enter your contact (email/phone)

2. **Select Photo**
   - Click 📷 Camera to take a photo
   - Or 📁 Pick Photo to select from gallery

3. **Get Location**
   - Click 📍 Get Current Location
   - App requests location permission

4. **Submit Report**
   - Click ✅ Report Found Person
   - App uploads to server
   - Shows success with match count

5. **Check Matches**
   - Check server terminal
   - See formatted match results
   - View confidence scores

## 📁 Project Structure

```
android_app/
├── app/
│   ├── build.gradle                    # App dependencies
│   └── src/main/
│       ├── java/com/society/foundperson/
│       │   ├── MainActivity.kt          # Main activity
│       │   └── api/
│       │       ├── ApiService.kt        # API interface
│       │       └── RetrofitClient.kt    # HTTP client config
│       ├── res/
│       │   ├── layout/
│       │   │   └── activity_main.xml    # UI layout
│       │   ├── values/
│       │   │   ├── colors.xml
│       │   │   ├── strings.xml
│       │   │   └── themes.xml
│       │   └── xml/
│       │       └── file_paths.xml       # File provider paths
│       └── AndroidManifest.xml
├── build.gradle                         # Project config
├── settings.gradle
└── gradle.properties
```

## 🔑 Key Classes

### `MainActivity.kt`
- Handles UI interactions
- Manages permissions (Camera, Location, Storage)
- Uploads photo with location data
- Displays results

### `ApiService.kt`
- Retrofit interface definition
- `uploadFoundPerson()` function
- Request/response data models

### `RetrofitClient.kt`
- Singleton HTTP client
- Server IP configuration
- OkHttp logging setup

## 📍 Location Permissions

```kotlin
ACCESS_FINE_LOCATION  // High accuracy GPS
ACCESS_COARSE_LOCATION // Approximate location
```

The app requests both. User must grant at least one.

## 📷 Camera Permissions

```kotlin
CAMERA  // Take photos
READ_EXTERNAL_STORAGE  // Pick from gallery
```

## 🌐 Server Communication

### Endpoint: `POST /api/report-found`

**Request:**
```
multipart/form-data
├── image: [binary file]
├── lat: double
├── lon: double
├── reporter_name: string
└── reporter_contact: string
```

**Success Response:**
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

## ⚙️ Configuration

### Update Server IP

File: `app/src/main/java/com/society/foundperson/api/RetrofitClient.kt`

```kotlin
// Local network
private const val BASE_URL = "http://192.168.1.100:5000/"

// Android Emulator (special IP for host)
private const val BASE_URL = "http://10.0.2.2:5000/"

// Replace 192.168.1.100 with your actual server IP
```

### Network Timeout

Current: 30 seconds for all operations
Edit in `RetrofitClient.kt`:
```kotlin
.connectTimeout(30, TimeUnit.SECONDS)
.readTimeout(30, TimeUnit.SECONDS)
.writeTimeout(30, TimeUnit.SECONDS)
```

## 🔍 Debugging

### View Network Logs

Logs are enabled by default:
```
Android Studio → View → Tool Windows → Logcat
```

Look for `HttpLoggingInterceptor` output.

### Mock Location (Emulator)

In Android Emulator:
1. Open Extended Controls (three dots)
2. Go to Location tab
3. Set latitude/longitude
4. Click "Set Location"

## 🆘 Troubleshooting

### App crashes on startup
```bash
./gradlew clean
./gradlew build
```

### IP address not working
- Verify server is running
- Check IP with `ifconfig` or `ipconfig`
- Ensure device is on same WiFi
- Try `http://10.0.2.2:5000/` for emulator

### Permission denied
- Check device Settings → Apps → Found Person → Permissions
- Grant Camera and Location

### Image not uploading
- Verify image is selected (preview shows)
- Check file size < 10MB
- Ensure `static/uploads/` exists on server

### No matches showing
- Add images to `static/database_images/`
- Check face recognition is working
- Verify server logs for errors

## 📱 Device Requirements

- Android 7.0+ (API 24+)
- 100MB free storage
- GPS/Location services
- Camera (optional but recommended)

## 🔒 Security

⚠️ **Development Only**

For production:
- Add HTTPS/SSL
- Add API authentication
- Implement rate limiting
- Add user authentication
- Validate image sizes
- Add CORS policies

## 📞 Support

For issues:
1. Check `QUICK_START.md`
2. Read `ANDROID_SETUP_GUIDE.md`
3. Check server logs
4. Check Android Studio Logcat
5. Verify network connectivity

## 📄 License

Part of Missing Person Finder project.

## 👥 Contributors

Built for community missing person detection system.

---

**Status: ✅ Ready for Use**
