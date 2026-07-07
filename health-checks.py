#!/usr/bin/env python3

import subprocess
import socket
import datetime
import os


def print_header(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def run_command(command):
    """Execute a Linux command and return its output."""
    try:
        output = subprocess.check_output(
            command,
            shell=True,
            universal_newlines=True
        )
        return output.strip()
    except subprocess.CalledProcessError as err:
        return "Error: {}".format(err)


def get_hostname_and_ip():

    print_header("SYSTEM INFORMATION")

    hostname = socket.gethostname()

    try:
        ip = socket.gethostbyname(hostname)
    except Exception:
        ip = "Unable to determine"

    print("Hostname      :", hostname)
    print("IP Address    :", ip)
    print("Current Time  :", datetime.datetime.now())


def check_load_average():

    print_header("LOAD AVERAGE")

    try:
        load1, load5, load15 = os.getloadavg()

        print("1 Minute :", load1)
        print("5 Minute :", load5)
        print("15 Minute:", load15)

    except Exception as err:
        print(err)


def check_disk_usage():

    print_header("DISK USAGE")

    print(run_command("df -h"))


def check_memory_usage():

    print_header("MEMORY USAGE")

    print(run_command("free -h"))


def check_cpu_usage():

    print_header("CPU INFORMATION")

    print(run_command("uptime"))


def check_filesystem():

    print_header("FILESYSTEM ABOVE 80%")

    print(run_command("df -h | awk 'NR==1 || int($5)>=80 {print}'"))


def main():

    print("*" * 60)
    print("        LINUX HEALTH MONITOR")
    print("*" * 60)

    get_hostname_and_ip()
    check_load_average()
    check_cpu_usage()
    check_memory_usage()
    check_disk_usage()
    check_filesystem()

    print("\nHealth Check Completed Successfully.")


if __name__ == "__main__":
    main()
