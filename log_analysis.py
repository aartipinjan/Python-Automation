#!/usr/bin/env python3

import os

LOG_DIRECTORY = "/var/log"

KEYWORDS = ["ERROR", "WARNING", "CRITICAL"]


def analyze_log_file(file_path):

    counts = {
        "ERROR": 0,
        "WARNING": 0,
        "CRITICAL": 0
    }

    try:
        with open(file_path, "r", errors="ignore") as logfile:

            for line in logfile:

                line = line.upper()

                for keyword in KEYWORDS:
                    if keyword in line:
                        counts[keyword] += 1

    except Exception:
        # Ignore binary files or permission issues
        return None

    return counts


def main():

    print("=" * 70)
    print("Linux Log Analyzer")
    print("=" * 70)

    total_error = 0
    total_warning = 0
    total_critical = 0

    for root, dirs, files in os.walk(LOG_DIRECTORY):

        for filename in files:

            filepath = os.path.join(root, filename)

            result = analyze_log_file(filepath)

            if result is None:
                continue

            if (result["ERROR"] or
                result["WARNING"] or
                result["CRITICAL"]):

                print("\nLog File :", filepath)
                print("ERROR    :", result["ERROR"])
                print("WARNING  :", result["WARNING"])
                print("CRITICAL :", result["CRITICAL"])

            total_error += result["ERROR"]
            total_warning += result["WARNING"]
            total_critical += result["CRITICAL"]

    print("\n" + "=" * 70)
    print("Overall Summary")
    print("=" * 70)
    print("Total ERROR    :", total_error)
    print("Total WARNING  :", total_warning)
    print("Total CRITICAL :", total_critical)


if __name__ == "__main__":
    main()
