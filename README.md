# Waydroid Manager

A lightweight desktop GUI built with Python and CustomTkinter to easily launch and stop **Waydroid** inside a **Weston** Wayland compositor window—ideal for X11 desktop environments (such as Linux Mint XFCE).

## Features

- **One-Click Launch:** Starts the `waydroid-container` service, opens a dedicated Weston window, and launches the full Waydroid UI automatically.
- **Clean Shutdown:** Stops the Waydroid session, terminates the Weston window, and stops the background container service to free up RAM.
- **Automated Setup:** Includes a `setup.sh` script that installs system dependencies, creates a Python virtual environment, and adds a Start Menu shortcut.

## Prerequisites

- A Debian/Ubuntu-based Linux distribution (tested on Linux Mint XFCE).
- **Waydroid** already installed and initialized (`sudo waydroid init`).

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/GabrielOlivierDEV/waydroid-manager.git
   cd waydroid-manager
   ```

2. Make the setup script executable and run it:
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

The script will automatically install `weston`, `python3-tk`, and `python3-venv`, set up the local `venv` with `customtkinter`, and register **Waydroid Manager** in your application menu.

## Usage

- Open **Waydroid Manager** from your Start Menu, or run the launcher script directly:
  ```bash
  ./start_waydroid.sh
  ```
- Click **▶ Start Waydroid** to boot the container and open the Android interface.
- Click **⏹ Close Weston and Container** when you are done to close the window and stop the background service.

*(Note: Starting and stopping the `waydroid-container` systemd service uses `pkexec`, which will prompt for your administrator password via a native system dialog).*

## Configuration

You can customize the window resolution, startup delay, socket name, and UI colors directly via the class constants at the top of `waydroid_launcher.py`:

- `WESTON_WIDTH` / `WESTON_HEIGHT` (default: `1280` x `720`)
- `WESTON_BOOT_DELAY` (default: `2` seconds)
- `SOCKET_NAME` (default: `"wayland-waydroid"`)

## License

This project is open source and available under the [MIT License](LICENSE).
