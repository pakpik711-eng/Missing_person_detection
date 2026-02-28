# Quick Fix Guide - All Issues

## ✅ Issue 1: Flask Server Not Accessible from Mobile App

**Problem**: Flask is running on `localhost:5000` (127.0.0.1) which only accepts local connections.

**Status**: ✅ **FIXED** - Updated `app.py` to bind to `0.0.0.0:5000`

**What to do**:
1. **Restart Flask server**:
   ```bash
   cd /home/ajayprasath/Music/Missing_person_detection
   python3 app.py
   ```
2. You should now see: `📍 Server running at: http://0.0.0.0:5000`
3. **Find your LAN IP**:
   ```bash
   hostname -I | awk '{print $1}'
   ```
   Or check: `ip addr show` or `ifconfig`
4. **Use that IP in your mobile app** (e.g., `http://192.168.1.100:5000`)

---

## ✅ Issue 2: React Native File Watcher Error (ENOSPC)

**Problem**: System limit for file watchers is too low for React Native projects.

**Current limit**: 65536 (may not be enough for large projects)

### Solution A: Increase Limit (Recommended - Best Performance)

**Temporary fix** (until reboot):
```bash
echo 524288 | sudo tee /proc/sys/fs/inotify/max_user_watches
```

**Permanent fix** (survives reboots):
```bash
echo fs.inotify.max_user_watches=524288 | sudo tee -a /etc/sysctl.conf
sudo sysctl -p
```

**After running**, restart Expo:
```bash
cd /home/ajayprasath/Music/Missing_person_detection/society-reporter
npm start
```

### Solution B: Use Polling (No Sudo Required - Slower)

If you can't use sudo, edit `metro.config.js`:

1. Open: `society-reporter/metro.config.js`
2. Uncomment the polling section:
   ```javascript
   config.watcher = {
     usePolling: true,
     interval: 1000,
   };
   ```
3. Restart Expo: `npm start`

**Note**: Polling is slower but works without sudo.

---

## 🚀 Complete Setup Steps

### Step 1: Fix File Watcher (Choose one method above)

### Step 2: Restart Flask Server
```bash
cd /home/ajayprasath/Music/Missing_person_detection
python3 app.py
```

**Verify**: Should see `http://0.0.0.0:5000` (not `localhost`)

### Step 3: Get Your LAN IP
```bash
hostname -I | awk '{print $1}'
```

### Step 4: Start React Native App
```bash
cd /home/ajayprasath/Music/Missing_person_detection/society-reporter
npm start
```

### Step 5: Configure Mobile App
- In the mobile app, set **Server address** to: `http://YOUR_LAN_IP:5000`
- Example: `http://192.168.1.100:5000`

---

## ✅ Verification Checklist

- [ ] Flask server shows `http://0.0.0.0:5000`
- [ ] File watcher limit increased (or polling enabled)
- [ ] Expo starts without ENOSPC error
- [ ] Mobile app can connect to Flask server
- [ ] Test submission works from mobile app

---

## 🆘 Still Having Issues?

### Flask still on localhost?
- Make sure you saved `app.py`
- Restart Flask server completely (Ctrl+C, then restart)

### Still getting ENOSPC?
- Try Solution B (polling) - no sudo needed
- Or check if you have multiple node_modules folders being watched

### Mobile app can't connect?
- Make sure Flask shows `0.0.0.0:5000`
- Check firewall: `sudo ufw allow 5000`
- Verify both devices on same network
- Try accessing Flask from browser: `http://YOUR_LAN_IP:5000`

---

**All fixes are ready! Just restart your servers.** 🚀

