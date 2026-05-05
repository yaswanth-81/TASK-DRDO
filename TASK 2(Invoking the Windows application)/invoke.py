import subprocess
import os

def open_app(app_path, args=None, wait=False):
    try:
        if not os.path.exists(app_path) and not app_path.endswith(".exe"):
            # Try opening from system PATH (like notepad, calc)
            cmd = [app_path]
        else:
            cmd = [app_path]

        if args:
            cmd.extend(args)

        if wait:
            subprocess.run(cmd)      # Wait until app closes
        else:
            subprocess.Popen(cmd)    # Run in background

        print("Application launched successfully!")

    except Exception as e:
        print("Error:", e)


# 🔹 Example usage
open_app("notepad.exe")  # Opens Notepad and waits until it closes
# open_app(r"C:\Program Files\Google\Chrome\Application\chrome.exe", ["https://www.google.com"])