#!/usr/bin/env python3

import subprocess
import socket
import getpass
import datetime


def run_command(command):
    """Run a Linux command and return its output."""
    try:
        output = subprocess.check_output(command, shell=True, universal_newlines=True)
        return output.strip()
    except subprocess.CalledProcessError as e:
        return f"Error: {e}"


def print_header(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def system_info():
    print_header("SYSTEM INFORMATION")

    print("Hostname      :", socket.gethostname())
    print("Username      :", getpass.getuser())
    print("Current Date  :", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


def disk_usage():
    print_header("DISK USAGE")
    print(run_command("df -h"))


def memory_usage():
    print_header("MEMORY USAGE")
    print(run_command("free -h"))


def cpu_load():
    print_header("CPU LOAD")
    print(run_command("uptime"))


def filesystem_usage():
    print_header("FILESYSTEM UTILIZATION (>80%)")
    cmd = "df -h | awk 'NR==1 || int($5)>=80 {print}'"
    print(run_command(cmd))


def top_processes():
    print_header("TOP 10 CPU CONSUMING PROCESSES")
    cmd = "ps -eo pid,user,%cpu,%mem,comm --sort=-%cpu | head"
    print(run_command(cmd))


def running_services():
    print_header("RUNNING SERVICES")
    print(run_command("systemctl list-units --type=service --state=running --no-pager"))


def failed_services():
    print_header("FAILED SERVICES")
    print(run_command("systemctl --failed --no-pager"))


def main():
    print("\n")
    print("*" * 60)
    print("        LINUX SYSTEM HEALTH CHECK REPORT")
    print("*" * 60)

    system_info()
    disk_usage()
    memory_usage()
    cpu_load()
    filesystem_usage()
    top_processes()
    running_services()
    failed_services()

    print("\nHealth Check Completed Successfully.")


if __name__ == "__main__":
    main()
