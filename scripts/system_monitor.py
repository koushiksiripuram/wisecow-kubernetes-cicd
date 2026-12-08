import psutil
import shutil
from datetime import datetime

def check_system():
    print(f"\nSystem Health Report - {datetime.now()}")
    print("-" * 40)

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = shutil.disk_usage("/")

    print(f"CPU Usage: {cpu}%")
    print(f"Memory Usage: {memory.percent}%")
    print(f"Disk Usage: {disk.used / disk.total * 100:.2f}%")

    if cpu > 80:
        print("WARNING: High CPU usage!")

    if memory.percent > 80:
        print("WARNING: High memory usage!")

    if disk.used / disk.total * 100 > 80:
        print("WARNING: Low disk space!")

    print("-" * 40)

if __name__ == "__main__":
    check_system()
