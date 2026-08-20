import subprocess
import time
import sys
import os
import json

app_tracker = {}

CONFIG_FILE_PATH = os.path.expanduser("~/Automation/Bouncer/config.json")
LOG_FILE_PATH = os.path.expanduser("~/Logs/Bouncer/logs.log")

def log_message(message):
    """Records the logs in the specfied log file"""
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
    formatted_msg = f"[{timestamp}] {message}"

    try:
        with open(LOG_FILE_PATH, "a") as f:
            f.write(formatted_msg + '\n')
    except:
        pass

def load_config():
    """Loads configuration from JSON file, falling back to defaults if missing or corrupted."""
    default_config = {
        "max_idle_seconds": 600,
        "check_interval": 5,
        "whitelist": [
            "Finder",
            "Terminal",
            "Cursor",
            "VS Code",
            "Spotify",
            "Slack",
            "Discord"
        ]
    }

    # Try to read and parse the JSON file
    try:
        with open(CONFIG_FILE_PATH, "r") as f:
            config = json.load(f)
            # Use default_config values as fallbacks if specific keys are missing
            return (
                config.get("max_idle_seconds", default_config["max_idle_seconds"]),
                config.get("check_interval", default_config["check_interval"]),
                config.get("whitelist", default_config["whitelist"])
            )
    except Exception:
        # If the file doesn't exist, is corrupted, or isn't valid JSON, fall back to defaults
        return (
            default_config["max_idle_seconds"],
            default_config["check_interval"],
            default_config["whitelist"]
        )

def run_applescript(script):
    """Runs AppleScript commands to talk to macOS."""
    try:
        output = subprocess.check_output(["osascript", "-e", script])
        return output.decode("utf-8").strip()
    except subprocess.CalledProcessError:
        return None

def get_active_app():
    """Gets the name of the app currently in the foreground."""
    script = 'tell application "System Events" to get name of first application process whose frontmost is true'
    return run_applescript(script)

def get_all_running_apps():
    """Gets a list of all running apps with visible windows."""
    script = 'tell application "System Events" to get name of every application process whose visible is true'
    apps = run_applescript(script)
    if apps:
        # AppleScript returns a comma-separated string; split it into a clean list
        return [app.strip() for app in apps.split(",")]
    return []

def quit_app(app_name):
    """Asks the macOS app to gracefully quit."""
    script = f'tell application "{app_name}" to quit'
    run_applescript(script)


MAX_IDLE_SECONDS, CHECK_INTERVAL, WHITELIST = load_config()

print("--------------------------------------------------")
print("  Mac Digital Bouncer is starting up...           ")
print(f"  Max Idle Time: {MAX_IDLE_SECONDS} seconds")
print(f"  Checking every {CHECK_INTERVAL} seconds")
print("  Press Ctrl+C in Terminal to stop.")
print("--------------------------------------------------\n")

try:
    while True:
        active_app = get_active_app()
        running_apps = get_all_running_apps()
        current_time = time.time()

        # If we successfully grabbed the active app, update its "last active" timestamp
        if active_app:
            app_tracker[active_app] = current_time

        # Check all currently running visible apps
        for app in running_apps:
            # Skip whitelisted apps
            if app in WHITELIST:
                continue

            # Start tracking any newly opened apps
            if app not in app_tracker:
                app_tracker[app] = current_time
                continue

            # Skip the app if you are currently using it
            if app == active_app:
                continue

            # Calculate how long the app has been sitting in the background
            idle_duration = current_time - app_tracker[app]
            if idle_duration > MAX_IDLE_SECONDS:
                log_message(f"[{time.strftime('%H:%M:%S')}] 💤 '{app}' idle for {int(idle_duration)}s. Sending quit command...")
                quit_app(app)
                if app in app_tracker:
                    del app_tracker[app]

        # Clean up tracker for apps you closed manually
        for tracked_app in list(app_tracker.keys()):
            if tracked_app not in running_apps:
                del app_tracker[tracked_app]

        time.sleep(CHECK_INTERVAL)

except KeyboardInterrupt:
    log_message("\n[!] Bouncer stopped by user.")
    sys.exit(0)
