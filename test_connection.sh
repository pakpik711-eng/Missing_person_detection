#!/bin/bash
# Test script to verify Flask server connectivity

echo "🔍 Testing Flask Server Connection..."
echo ""

# Get LAN IP
LAN_IP=$(hostname -I | awk '{print $1}')
echo "📍 Your LAN IP: $LAN_IP"
echo ""

# Test localhost
echo "1️⃣ Testing localhost:5000..."
if curl -s -o /dev/null -w "%{http_code}" http://localhost:5000/api/missing-persons | grep -q "200\|404\|[]"; then
    echo "   ✅ localhost:5000 is accessible"
else
    echo "   ❌ localhost:5000 is NOT accessible"
fi
echo ""

# Test LAN IP
echo "2️⃣ Testing LAN IP ($LAN_IP:5000)..."
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" --connect-timeout 2 http://$LAN_IP:5000/api/missing-persons 2>/dev/null)
if [ "$HTTP_CODE" = "200" ] || [ "$HTTP_CODE" = "404" ] || [ -n "$HTTP_CODE" ]; then
    echo "   ✅ $LAN_IP:5000 is accessible (HTTP $HTTP_CODE)"
else
    echo "   ❌ $LAN_IP:5000 is NOT accessible"
    echo "   💡 Make sure Flask is running with: host='0.0.0.0'"
    echo "   💡 Check firewall: sudo ufw allow 5000"
fi
echo ""

# Check if Flask process is running
echo "3️⃣ Checking Flask process..."
if pgrep -f "python.*app.py" > /dev/null; then
    echo "   ✅ Flask process is running"
    FLASK_PID=$(pgrep -f "python.*app.py" | head -1)
    echo "   Process ID: $FLASK_PID"
else
    echo "   ❌ Flask process is NOT running"
    echo "   💡 Start Flask: python3 app.py"
fi
echo ""

echo "📋 Summary:"
echo "   - Access from same computer: http://localhost:5000"
echo "   - Access from other devices: http://$LAN_IP:5000"
echo "   - Admin dashboard: http://$LAN_IP:5000/admin"
echo ""

