# Society Reporter (Expo React Native)

Mobile companion for community members to upload sightings of missing persons. Users capture an image, append their live GPS coordinates, and submit to the Flask backend (`/api/report-found`). Matches are displayed in the Flask terminal for investigators.

## Prerequisites

- Node.js 18+
- Expo CLI (`npm install -g expo` optional but recommended)
- Running Flask server from the repo root (`python app.py`). Ensure `app.py` prints "Missing Person Finder is starting..." and exposes `http://<your-ip>:5000` on the same Wi-Fi network.

## Setup

```bash
cd society-reporter
npm install # already run but safe to repeat
```

## Running the app

```bash
# start Expo dev server
npm start
```

- Press `w` for web preview, or scan the QR code with Expo Go (Android/iOS) while on the same network as your computer.
- If using a device, edit the **Server address** field in the app to `http://<your-computer-ip>:5000` (e.g., `http://192.168.0.42:5000`).

## Using the reporter

1. Enter your name and contact info so investigators can follow up.
2. Tap **Select photo** to pick an image of the person you found.
3. Tap **Get current location** (grant permission). Live lat/lon appear under the button.
4. Confirm the server address and hit **Upload & Notify**.
5. Watch the terminal where Flask runs; it prints the match summary, including database hits from the AI search.

## Dependencies added

- `expo-image-picker` – choose a photo from device gallery.
- `expo-location` – capture precise GPS coordinates.

These permissions are declared inside `app.json` for both Android and iOS.

## Troubleshooting

- **No matches but person exists**: ensure `static/database_images` contains clear reference images. The AI matcher runs server-side.
- **Network errors**: confirm that the device and server share the same Wi-Fi network and that firewalls allow port `5000`.
- **Location stuck**: open device settings and grant location access to Expo Go / app.

Happy reporting! Your submissions help the community bring families back together.
