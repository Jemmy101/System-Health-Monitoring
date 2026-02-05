# """
# system_health.py
# A simple system health monitor that checks disk, CPU, and memory usage.
# Prints warnings if usage exceeds defined thresholds.

# Requires: psutil (install via pip: pip install psutil)
# """

import os
import shutil
import psutil
from datetime import datetime

# Thresholds

DISK_THRESHOLD = 80
CPU_THRESHOLD = 75
MEMORY_THRESHOLD = 75

#Log file
LOG_FILE = "system_health.log"

def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_message = f"[{timestamp}] {message}"
    print(full_message)
    try:
        with open(LOG_FILE,"a") as f:
            f.write(full_message + "\n")
    except Exception as e:
        log(f"f[{timestamp}] Error: Could not write to log file:{e}")

def check_disk_usage(path= "/"):
    try:
        usage = shutil.disk_usage(path)
        percent_used = usage.used / usage.total * 100
        log(f"Disk usage: {percent_used:.2f}%")
        if(percent_used > DISK_THRESHOLD):
            log("Warning: Disk usage exceeds threshold!")
    except Exception as e:
        log(f"ERROR checking disk usage: {e}")

def check_cpu_usage():
    try:
        percent = psutil.cpu_percent(interval =1)
        log(f"CPU usage: {percent:.2f}%")
        if percent>CPU_THRESHOLD:
            log("Warning: CPU usage exceeds threshold!")
    except Exception as e:
        log(f"ERROR checking cpu usage:{e}")

def check_memory_usage():
    try:
        memory=psutil.virtual_memory()
        percent = memory.percent
        log(f"Memory usage: {percent:.2f}%")
        if percent > MEMORY_THRESHOLD:
            log("Warning: Memory usage exceeds threshold!")
    except Exception as e:
        log(f"ERROR checking Memory usage: {e}")

def main():
    log("=== System Health Monitor ===")
    check_disk_usage()
    check_cpu_usage()
    check_memory_usage()
    log("=== MONITORING COMPLETE ===")

if __name__ =="__main__":
    main()