# """
# system_health.py
# A simple system health monitor that checks disk, CPU, and memory usage.
# Prints warnings if usage exceeds defined thresholds.

# Requires: psutil (install via pip: pip install psutil)
# """

import os
import shutil
import psutil

# Thresholds

DISK_THRESHOLD = 80
CPU_THRESHOLD = 75
MEMORY_THRESHOLD = 75

def check_disk_usage(path= "/"):
    usage = shutil.disk_usage(path)
    percent_used = usage.used / usage.total * 100
    print(f"Disk usage: {percent_used:.2f}%")
    if(percent_used > DISK_THRESHOLD):
        print("Warning: Disk usage exceeds threshold!")

def check_cpu_usage():
    percent = psutil.cpu_percent(interval =1)
    print(f"CPU usage: {percent:.2f}%")
    if percent>CPU_THRESHOLD:
        print("Warning: CPU usage exceeds threshold!")

def check_memory_usage():
    memory=psutil.virtual_memory()
    percent = memory.percent
    print(f"Memory usage: {percent:.2f}%")
    if percent > MEMORY_THRESHOLD:
        print("Warning: Memory usage exceeds threshold!")

def main():
    print("=== System Health Monitor ===")
    check_disk_usage()
    check_cpu_usage()
    check_memory_usage()
    print("=== MONITORING COMPLETE ===")

if __name__ =="__main__":
    main()