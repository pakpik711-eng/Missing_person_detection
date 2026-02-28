# Text-Only SMS Guide

## ✅ What's New

The SMS system now supports **text-only SMS** mode, which has a **higher delivery success rate** than MMS (with images).

## 🎯 Why Use Text-Only SMS?

- ✅ **Higher delivery rate**: Text-only SMS is more reliable than MMS
- ✅ **Faster delivery**: No image processing delays
- ✅ **Works on all phones**: Some carriers block MMS from unknown numbers
- ✅ **Lower cost**: SMS is cheaper than MMS
- ✅ **Better for trial accounts**: More likely to work with unverified numbers

## 🚀 How to Use

### Option 1: Enable Globally (Recommended)

Set an environment variable before starting Flask:

```bash
export SMS_TEXT_ONLY=true
python3 app.py
```

Or add it to your shell profile (`~/.bashrc` or `~/.zshrc`):

```bash
echo 'export SMS_TEXT_ONLY=true' >> ~/.bashrc
source ~/.bashrc
```

### Option 2: Enable in Code

Edit `sms_sender.py` line 18:

```python
self.text_only_mode = True  # Always use text-only SMS
```

### Option 3: Per-Call Control

When calling `send_found_person_alert`, pass `text_only=True`:

```python
sms_sender.send_found_person_alert(
    to_phone="+919360477284",
    missing_person_name="John Doe",
    found_person_image_url="https://...",
    reporter_name="Jane",
    reporter_contact="+1234567890",
    location_lat=10.8264,
    location_lon=77.0604,
    text_only=True  # Send text-only SMS
)
```

## 📱 What Gets Sent

### Text-Only SMS Includes:
- ✅ Match alert message
- ✅ Missing person name
- ✅ Match confidence
- ✅ Google Maps location link
- ✅ Reporter name and contact
- ✅ Image URL (as text link)

### MMS Includes:
- ✅ All of the above
- ✅ Image attached (if delivery succeeds)

## 🔄 Automatic Fallback

Even if you don't enable text-only mode, the system will:
1. **Try MMS first** (with image)
2. **If MMS fails**, automatically fallback to **text-only SMS**
3. **Log the fallback** in terminal

## 📊 Comparison

| Feature | Text-Only SMS | MMS (with Image) |
|---------|--------------|------------------|
| Delivery Rate | ✅ High (~95%) | ⚠️ Medium (~70%) |
| Speed | ✅ Fast | ⚠️ Slower |
| Cost | ✅ Lower | ⚠️ Higher |
| Image | ❌ URL only | ✅ Attached |
| Trial Accounts | ✅ Works better | ⚠️ May fail |

## 🧪 Testing

### Test Text-Only Mode:

```bash
# Enable text-only mode
export SMS_TEXT_ONLY=true

# Restart Flask server
python3 app.py

# Submit a found person report from mobile app
# Check terminal - should see "📝 Sending text-only SMS"
```

### Test MMS Mode:

```bash
# Disable text-only mode (or don't set it)
unset SMS_TEXT_ONLY

# Restart Flask server
python3 app.py

# Submit a found person report from mobile app
# Check terminal - should see "📤 Attempting to send MMS"
```

## 💡 Recommendations

1. **For Trial Accounts**: Use text-only mode (`SMS_TEXT_ONLY=true`)
2. **For Production**: Try MMS first, with automatic fallback
3. **For Testing**: Use text-only mode for faster, more reliable testing
4. **For Verified Numbers**: MMS should work fine

## 🔍 Troubleshooting

### SMS Still Not Delivered?

1. **Verify recipient number** in Twilio Console (trial accounts)
2. **Check Twilio logs**: https://console.twilio.com/us1/monitor/logs/sms
3. **Try text-only mode**: `export SMS_TEXT_ONLY=true`
4. **Wait 5-10 minutes**: International SMS can be delayed
5. **Check spam folder**: Some phones filter unknown numbers

### Want to Switch Back to MMS?

```bash
unset SMS_TEXT_ONLY
# Or set to false
export SMS_TEXT_ONLY=false
```

---

**Quick Start**: `export SMS_TEXT_ONLY=true && python3 app.py` 🚀

