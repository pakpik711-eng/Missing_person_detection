# 🔧 Fix: Server Not Accessible from Network

## Problem
Flask server is only accessible from `localhost` (127.0.0.1), not from other devices on the network.

## ✅ Solution

### Step 1: Stop Current Flask Server
In the terminal where Flask is running:
```
Press: Ctrl+C
```

### Step 2: Restart Flask Server
```bash
cd /home/ajayprasath/Music/Missing_person_detection
python3 app.py
```

You should now see:
```
📍 Server running at: http://0.0.0.0:5000 (use your LAN IP on devices)
```

**NOT:**
```
📍 Server running at: http://localhost:5000  ❌ (Wrong!)
```

### Step 3: Verify It's Working

**From same computer:**
```bash
curl http://localhost:5000/api/missing-persons
```

**From another device (or test script):**
```bash
./test_connection.sh
```

Or manually:
```bash
curl http://172.17.9.180:5000/api/missing-persons
```

### Step 4: Check Firewall (if still not working)

```bash
# Allow port 5000
sudo ufw allow 5000

# Or check firewall status
sudo ufw status
```

## 🎯 What Changed

**Before (app.py line 305):**
```python
app.run(debug=True, port=5000)  # Only localhost
```

**After (app.py line 305):**
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # All interfaces
```

## 📱 Access URLs

- **Same computer**: `http://localhost:5000`
- **Other devices**: `http://172.17.9.180:5000`
- **Admin dashboard**: `http://172.17.9.180:5000/admin`

## ✅ Verification

After restarting, run:
```bash
netstat -tuln | grep 5000
```

Should show:
```
tcp    0    0 0.0.0.0:5000    0.0.0.0:*    LISTEN
```

**NOT:**
```
tcp    0    0 127.0.0.1:5000  0.0.0.0:*    LISTEN  ❌
```

---

**Just restart Flask and it will work!** 🚀

