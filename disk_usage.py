#!/usr/bin/env python3

import datetime
import random


def check_disk_space_alert(disk_usage_percentage, log_file='disk_alerts.log'):
    """
    Simulates a disk space alert.
    """

    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    if disk_usage_percentage >= 80:
        message = f"{timestamp} WARNING: Disk space is {disk_usage_percentage:.2f}% full! Please free up space."
    else:
        message = f"{timestamp} INFO: Disk space is {disk_usage_percentage:.2f}% full. No alert needed."

    with open(log_file, "a") as f:
        f.write(message + "\n")

    print(message)


current_percentage = random.uniform(50, 95)

check_disk_space_alert(current_percentage)
