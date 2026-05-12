#!/bin/bash

# Navigate to project directory
cd ~/lead-gen/hvac/

echo "🚀 Initializing HVAC Lead Gen Environment..."

# 1. Install dependencies
echo "📦 Installing dependencies..."
pip install flask flask-cors requests

# 2. Start the relay server in the background
echo "🌐 Starting Airtable relay server on localhost:5000..."
nohup python3 submit.py > server.log 2>&1 &

# 3. Open the landing page in default browser
echo "📄 Opening landing page..."
open index.html

echo "✅ System active. Server running in background (see server.log)."
