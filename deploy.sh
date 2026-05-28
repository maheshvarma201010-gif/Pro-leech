#!/bin/bash

# hemanth-WZML One-Click VPS Deploy Script
# Author: hemanth

echo "🚀 Starting hemanth-WZML Deployment..."

# 1. Update and Install Dependencies
echo "📦 Installing system dependencies..."
sudo apt-get update && sudo apt-get upgrade -y
sudo apt-get install -y python3 python3-pip python3-venv ffmpeg aria2 qbittorrent git libmagic1

# 2. Clone Repository (if not already in it)
if [ ! -f "requirements.txt" ]; then
    echo "git clone https://github.com/hemanth/hemanth-WZML.git"
    git clone https://github.com/hemanth/hemanth-WZML.git
    cd hemanth-WZML
fi

# 3. Setup Virtual Environment
echo "🐍 Setting up Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# 4. Install Requirements
echo "📥 Installing Python requirements..."
pip install --upgrade pip
pip install -r requirements.txt

# 5. Check for config.py
if [ ! -f "config.py" ]; then
    echo "⚠️ config.py not found! Please create it before starting the bot."
    cp sample_config.py config.py
    echo "ℹ️ sample_config.py copied to config.py. Please edit it."
fi

# 6. Final Instructions
echo "✅ Deployment Complete!"
echo "----------------------------------------------------"
echo "To start the bot:"
echo "1. Edit config.py with your credentials."
echo "2. Run: source venv/bin/activate && python3 -m bot"
echo "----------------------------------------------------"
