#!/bin/bash
# Script to restart Flask server with proper network binding

echo "🛑 Stopping any running Flask servers..."
pkill -f "python.*app.py" 2>/dev/null
sleep 2

echo "🚀 Starting Flask server..."
echo "📍 Server will be accessible at:"
echo "   - Local: http://localhost:5000"
echo "   - Network: http://$(hostname -I | awk '{print $1}'):5000"
echo "   - Admin: http://$(hostname -I | awk '{print $1}'):5000/admin"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

cd "$(dirname "$0")"
python3 app.py

