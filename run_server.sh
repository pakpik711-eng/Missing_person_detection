#!/bin/bash

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}Missing Person Finder - Server Start${NC}"
echo -e "${BLUE}========================================${NC}\n"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 is not installed${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Python found: $(python3 --version)${NC}\n"

# Check if required packages are installed
echo -e "${YELLOW}Checking dependencies...${NC}"

packages=("flask" "flask_cors" "keras_facenet" "PIL" "numpy")
missing_packages=()

for package in "${packages[@]}"; do
    python3 -c "import $package" 2>/dev/null
    if [ $? -ne 0 ]; then
        missing_packages+=("$package")
    fi
done

if [ ${#missing_packages[@]} -gt 0 ]; then
    echo -e "${YELLOW}⚠️  Missing packages: ${missing_packages[@]}${NC}"
    echo -e "${YELLOW}Installing required packages...${NC}\n"
    pip3 install flask flask-cors keras-facenet pillow numpy
    echo ""
fi

# Check folders
echo -e "${YELLOW}Checking folders...${NC}"
mkdir -p static/uploads
mkdir -p static/database_images

if [ -d "static/uploads" ] && [ -d "static/database_images" ]; then
    echo -e "${GREEN}✅ Required folders exist${NC}\n"
else
    echo -e "${RED}❌ Failed to create folders${NC}"
    exit 1
fi

# Start Flask server
echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}Starting Flask Server...${NC}"
echo -e "${BLUE}========================================${NC}\n"
echo -e "${GREEN}📍 Server will run at: http://localhost:5000${NC}"
echo -e "${GREEN}📱 Android App should connect to your local IP${NC}\n"
echo -e "${YELLOW}To find your local IP, run in another terminal:${NC}"
echo -e "${YELLOW}  Linux/Mac: ${RED}ifconfig${NC}"
echo -e "${YELLOW}  Windows: ${RED}ipconfig${NC}\n"
echo -e "${YELLOW}Press Ctrl+C to stop the server${NC}\n"

python3 app.py
