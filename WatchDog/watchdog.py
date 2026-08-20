import time
import psutil
from datetime import datetime
import os
import json


CONFIG_FILE_PATH = os.path.expanduser("~/Automation/WatchDog/config.json")
LOGS_FILE_PATH = os.path.expanduser("~/Logs/WatchDog/logs.log")

def log_message(message):
    try:
        with open(LOGS_FILE_PATH, "a") as f:
            f.write(message)
    except Exception as e:
            pass
        
def monitor_system():
    CHECK_INTERVAL,CPU_THRESHOLD,RAM_THRESHOLD = load_config()
    print(f"Staring System Watchdog with {CHECK_INTERVAL} {CPU_THRESHOLD} {RAM_THRESHOLD}......... ")

    while True:

        current_cpu = psutil.cpu_percent(interval=1)
        current_ram = psutil.virtual_memory().percent
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if current_cpu > CPU_THRESHOLD:
            print(f"{timestamp} High CPU Usage Detected! : {current_cpu}")
        
        if current_ram > RAM_THRESHOLD:
            print(f"{timestamp} High Ram usage Detected! : {current_ram}")

        

        time.sleep(CHECK_INTERVAL)



def load_config():
    default_config = {
        "cpu_threshold" : 80.0,
        "ram_threshold" : 80.0,
        "check_interval" : 5,
    }

    try:
        with open(CONFIG_FILE_PATH, "r") as f:
            config = json.load(f)
            return (config["check_interval"],config["cpu_threshold"],config["ram_threshold"])
    except Exception as e:
        print(f"Something went wrong: {e}")
        return (default_config["check_interval"],default_config["cpu_threshold"],default_config["ram_threshold"])

if __name__ == "__main__":
    try:
        monitor_system()
    except KeyboardInterrupt:
        print("Gracefully shutting down.....")


