import os
import subprocess
import time
import pyautogui

# Path to Aronium executable; can be overridden by the environment variable
ARONIUM_PATH = os.environ.get("ARONIUM_PATH", r"C:\\Program Files\\Aronium\\Aronium.exe")

def open_aronium():
    """Launch Aronium and automatically type the password."""
    subprocess.Popen([ARONIUM_PATH])
    time.sleep(5)
    pyautogui.typewrite("123456")
    pyautogui.press("enter")
