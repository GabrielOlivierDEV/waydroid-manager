#!/bin/bash

# Ensures the script runs inside its own directory, even with spaces in the path
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

if ! command -v waydroid &> /dev/null; then
    echo "WARNING: Waydroid is not installed on this system."
    echo "Please install it first following the official guide: https://waydro.id"
    echo "Continuing with Waydroid Manager setup..."
    echo ""
fi

echo "=== 1. Installing system dependencies (Weston and Tkinter) ==="
sudo apt update
sudo apt install -y weston python3-tk python3-venv

echo "=== 2. Creating Python virtual environment and installing CustomTkinter ==="
python3 -m venv venv
./venv/bin/pip install --upgrade pip
./venv/bin/pip install customtkinter

echo "=== 3. Granting execution permission to the launcher ==="
chmod +x "$DIR/start_waydroid.sh"

echo "=== 4. Creating Start Menu shortcut ==="
mkdir -p ~/.local/share/applications
cat << EOF > ~/.local/share/applications/waydroid-manager.desktop
[Desktop Entry]
Version=1.0
Type=Application
Name=Waydroid Manager
Comment=Start and close Waydroid with Weston
Exec="$DIR/start_waydroid.sh"
Icon=waydroid
Terminal=false
Categories=System;Utility;
EOF

update-desktop-database ~/.local/share/applications/

echo "=== Installation completed successfully! ==="
