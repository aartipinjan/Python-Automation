
import psutil
import socket
import os

def get_hostname_and_ip():
    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)
        print(f"\n--- System Identification ---")
        print(f"  Hostname: {hostname}")
        print(f"  IP Address: {ip_address}")
    except Exception as e:
        print(f"Error getting hostname or IP: {e}")

def check_load_average():
    try:
        # os.getloadavg() returns a tuple of 3 floats: 1, 5, and 15 minute load averages
        load1, load5, load15 = os.getloadavg()
        print(f"\n--- Load Average ---")
        print(f"  1-minute Load Average: {load1:.2f}")
        print(f"  5-minute Load Average: {load5:.2f}")
        print(f"  15-minute Load Average: {load15:.2f}")
        # A common rule of thumb is that load average should not exceed the number of CPU cores.
        # psutil.cpu_count(logical=True) gives the number of logical cores.
        num_cores = psutil.cpu_count(logical=True)
        if num_cores and load5 > num_cores:
            print(f"  WARNING: 5-minute load average ({load5:.2f}) is higher than CPU cores ({num_cores})!")
    except Exception as e:
        print(f"Error checking load average: {e}")

def check_disk_usage():
    try:
        disk = psutil.disk_usage('/')
        print(f"\n--- Disk Usage ---")
        print(f"  Total: {disk.total / (1024**3):.2f} GB")
        print(f"  Used: {disk.used / (1024**3):.2f} GB")
        print(f"  Free: {disk.free / (1024**3):.2f} GB")
        print(f"  Percentage: {disk.percent}% Used")
        if disk.percent >= 80:
            print("  WARNING: Disk space is high (>=80%)!")
    except Exception as e:
        print(f"Error checking disk usage: {e}")

def check_memory_usage():
    try:
        mem = psutil.virtual_memory()
        print(f"\n--- Memory Usage ---")
        print(f"  Total: {mem.total / (1024**3):.2f} GB")
        print(f"  Used: {mem.used / (1024**3):.2f} GB")
        print(f"  Free: {mem.free / (1024**3):.2f} GB")
        print(f"  Percentage: {mem.percent}% Used")
        if mem.percent >= 80:
            print("  WARNING: Memory usage is high (>=80%)!")
    except Exception as e:
        print(f"Error checking memory usage: {e}")

def main_health_check():
    print("\n========== Linux System Health Monitor ==========")
    get_hostname_and_ip()
    check_load_average()
    check_disk_usage()
    check_memory_usage()
    print("\n================ Health Check Complete ================")

if __name__ == '__main__':
    main_health_check()
