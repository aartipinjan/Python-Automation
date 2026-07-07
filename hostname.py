#!/usr/bin/env python3

import socket
import getpass
import datetime

# Get hostname
hostname = socket.gethostname()
print(f"Hostname: {hostname}")

# Get username
username = getpass.getuser()
print(f"Username: {username}")

# Get current date
current_date = datetime.date.today()
print(f"Current Date: {current_date}")
