#!/usr/bin/env python3

import subprocess
import sys


def check_specific_services(service_names):
    """
    Check the status of the specified systemd services.
    """

    print("=" * 50)
    print("      Service Status Check")
    print("=" * 50)

    for service_name in service_names:

        try:
            result = subprocess.run(
                ["systemctl", "is-active", service_name],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                universal_newlines=True,
                check=False
            )

            status = result.stdout.strip()

            if status == "active":
                print(f"{service_name:<15} : Running")

            elif status == "inactive":
                print(f"{service_name:<15} : Stopped")

            elif status == "failed":
                print(f"{service_name:<15} : Failed")

            elif status == "":
                print(f"{service_name:<15} : Not Installed")

            else:
                print(f"{service_name:<15} : {status}")

        except FileNotFoundError:
            print("Error: systemctl command not found.")
            sys.exit(1)

        except Exception as err:
            print(f"{service_name:<15} : Error - {err}")


def main():

    services = [
        "sshd",
        "httpd",
        "nginx",
        "docker"
    ]

    check_specific_services(services)


if __name__ == "__main__":
    main()
