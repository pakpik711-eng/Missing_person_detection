# Fix: ENOSPC File Watcher Error

## The Problem

React Native/Expo Metro bundler needs to watch many files, but Linux has a limit on file watchers. When you see:

```
Error: ENOSPC: System limit for number of file watchers reached
```

This means the system limit is too low.

## ✅ Quick Fix (Temporary - Until Reboot)

Run this command in your terminal:

```bash
echo 524288 | sudo tee /proc/sys/fs/inotify/max_user_watches
```

**Note**: You'll need to enter your password. This fix lasts until you reboot.

## ✅ Permanent Fix

To make it permanent (survives reboots), run:

```bash
echo fs.inotify.max_user_watches=524288 | sudo tee -a /etc/sysctl.conf
sudo sysctl -p
```

**Note**: You'll need to enter your password twice.

## 🔍 Check Current Limit

To see your current limit:

```bash
cat /proc/sys/fs/inotify/max_user_watches
```

Default is usually `8192` or `65536`. We're setting it to `524288` which is plenty for React Native projects.

## 🚀 After Fixing

1. **Restart your terminal** (or run `source ~/.bashrc` if you added it to your profile)
2. **Navigate to your React Native project**:
   ```bash
   cd /home/ajayprasath/Music/Missing_person_detection/society-reporter
   ```
3. **Start Expo again**:
   ```bash
   npm start
   ```

## 💡 Alternative: Use Polling (Slower but Works)

If you can't use sudo, you can make Metro use polling instead of file watching:

1. Create or edit `metro.config.js` in your `society-reporter` folder:

```javascript
const { getDefaultConfig } = require('expo/metro-config');

const config = getDefaultConfig(__dirname);

// Use polling instead of file watching
config.watchFolders = [];
config.watcher = {
  usePolling: true,
  interval: 1000,
};

module.exports = config;
```

2. Restart Expo: `npm start`

**Note**: Polling is slower than file watching, but it works without sudo.

---

**Recommended**: Use the permanent fix (sudo method) for best performance! 🚀

