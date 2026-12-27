import os
import subprocess
import threading
import time
import customtkinter as ctk

# Global theme
APPEARANCE_MODE = "dark"
COLOR_THEME = "blue"

ctk.set_appearance_mode(APPEARANCE_MODE)
ctk.set_default_color_theme(COLOR_THEME)


class WaydroidLauncher(ctk.CTk):
    # Window and layout
    WINDOW_WIDTH = 380
    WINDOW_HEIGHT = 250
    BTN_WIDTH = 240
    BTN_HEIGHT = 42
    BTN_PADY = 8

    FONT_FAMILY = "Roboto"
    FONT_TITLE_SIZE = 20
    FONT_BODY_SIZE = 14

    # Waydroid and weston settings
    SOCKET_NAME = "wayland-waydroid"
    WESTON_WIDTH = 1280
    WESTON_HEIGHT = 720
    WESTON_BOOT_DELAY = 2
    SERVICE_NAME = "waydroid-container"

    # Color
    COLOR_START = "#2e7d32"
    COLOR_START_HOVER = "#1b5e20"
    COLOR_STOP = "#c62828"
    COLOR_STOP_HOVER = "#8e0000"

    COLOR_STATUS_IDLE = "gray"
    COLOR_STATUS_LOADING = "#ffb74d"
    COLOR_STATUS_RUNNING = "#81c784"
    COLOR_TEXT_DEFAULT = "white"

    # UI texts
    APP_TITLE = "Waydroid Manager"
    APP_SUBTITLE = "Waydroid + Weston"
    BTN_START_TEXT = "▶ Start Waydroid"
    BTN_CLOSE_TEXT = "⏹ Close Weston and Container"

    STATUS_PREFIX = "Status"
    STATUS_STOPPED = "Stopped"
    STATUS_STARTING_CONTAINER = "Starting container..."
    STATUS_OPENING_WESTON = "Opening Weston window..."
    STATUS_RUNNING = "Running Waydroid"
    STATUS_ENDING_SESSION = "Ending session..."
    STATUS_STOPPING_CONTAINER = "Stopping container..."

    def __init__(self):
        super().__init__()

        self.title(self.APP_TITLE)
        self.geometry(f"{self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT}")
        self.resizable(False, False)

        # Title
        self.label_title = ctk.CTkLabel(
            self,
            text=self.APP_SUBTITLE,
            font=(self.FONT_FAMILY, self.FONT_TITLE_SIZE, "bold"),
        )
        self.label_title.pack(pady=(20, 5))

        # Status
        self.label_status = ctk.CTkLabel(
            self,
            text=f"{self.STATUS_PREFIX}: {self.STATUS_STOPPED}",
            text_color=self.COLOR_STATUS_IDLE,
            font=(self.FONT_FAMILY, self.FONT_BODY_SIZE),
        )
        self.label_status.pack(pady=(0, 20))

        # Start button
        self.btn_start = ctk.CTkButton(
            self,
            text=self.BTN_START_TEXT,
            fg_color=self.COLOR_START,
            hover_color=self.COLOR_START_HOVER,
            height=self.BTN_HEIGHT,
            width=self.BTN_WIDTH,
            font=(self.FONT_FAMILY, self.FONT_BODY_SIZE, "bold"),
            command=self.start_thread,
        )
        self.btn_start.pack(pady=self.BTN_PADY)

        # Close button
        self.btn_close = ctk.CTkButton(
            self,
            text=self.BTN_CLOSE_TEXT,
            fg_color=self.COLOR_STOP,
            hover_color=self.COLOR_STOP_HOVER,
            height=self.BTN_HEIGHT,
            width=self.BTN_WIDTH,
            font=(self.FONT_FAMILY, self.FONT_BODY_SIZE, "bold"),
            command=self.close_thread,
        )
        self.btn_close.pack(pady=self.BTN_PADY)

        self.weston_process = None

    def update_status(self, text, color=COLOR_TEXT_DEFAULT):
        self.label_status.configure(
            text=f"{self.STATUS_PREFIX}: {text}", text_color=color
        )

    def start_thread(self):
        threading.Thread(target=self.start_waydroid, daemon=True).start()

    def start_waydroid(self):
        self.btn_start.configure(state="disabled")
        self.update_status(self.STATUS_STARTING_CONTAINER, self.COLOR_STATUS_LOADING)

        subprocess.run(["pkexec", "systemctl", "start", self.SERVICE_NAME])

        self.update_status(self.STATUS_OPENING_WESTON, self.COLOR_STATUS_LOADING)

        env = os.environ.copy()
        env["WAYLAND_DISPLAY"] = self.SOCKET_NAME

        self.weston_process = subprocess.Popen(
            [
                "weston",
                f"--socket={self.SOCKET_NAME}",
                f"--width={self.WESTON_WIDTH}",
                f"--height={self.WESTON_HEIGHT}",
            ]
        )

        time.sleep(self.WESTON_BOOT_DELAY)

        self.update_status(self.STATUS_RUNNING, self.COLOR_STATUS_RUNNING)

        subprocess.Popen(["waydroid", "show-full-ui"], env=env)

        self.btn_start.configure(state="normal")

    def close_thread(self):
        threading.Thread(target=self.close_all, daemon=True).start()

    def close_all(self):
        self.btn_close.configure(state="disabled")
        self.update_status(self.STATUS_ENDING_SESSION, self.COLOR_STATUS_LOADING)

        subprocess.run(["waydroid", "session", "stop"])

        if self.weston_process:
            self.weston_process.terminate()
            self.weston_process = None
        subprocess.run(["pkill", "-f", self.SOCKET_NAME])

        self.update_status(self.STATUS_STOPPING_CONTAINER, self.COLOR_STATUS_LOADING)
        subprocess.run(["pkexec", "systemctl", "stop", self.SERVICE_NAME])

        self.update_status(self.STATUS_STOPPED, self.COLOR_STATUS_IDLE)
        self.btn_close.configure(state="normal")


if __name__ == "__main__":
    app = WaydroidLauncher()
    app.mainloop()
