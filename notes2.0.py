#!/usr/bin/env python3
"""
System Report Script (Simplified)

Gathers basic system information and prints a concise report.
"""

import argparse
import os
import sys
import platform
import datetime
import subprocess
import getpass
import uuid
import hashlib
import smtplib
import ssl
from email.message import EmailMessage

# -----------------------------
# Helper functions
# -----------------------------

def _run_command(cmd):
    """
    Run a system command and capture stdout safely.
    """
    try:
        res = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            shell=true,
        )
        if res.returncode == 0:
            return res.stdout.strip()
        else:
            return f"(nonzero exit {res.returncode}) {res.stderr.strip()}"
    except Exception as e:
        return f"(error running command) {e}"


def _basic_system_info():
    return {
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "user": getpass.getuser(),
        "hostname": platform.node(),
        "platform": platform.platform(),
        "python_version": platform.python_version(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "uuid_hash": hashlib.sha256(
            str(uuid.getnode()).encode()
        ).hexdigest()[:16],
    }


def _process_list():
    if os.name == "nt":
        return _run_command(["tasklist"])
    else:
        return _run_command(["ps", "aux"])


# -----------------------------
# Main
# -----------------------------

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-processes", action="store_true",
                        help="Skip listing processes")
    args = parser.parse_args()

    report = _basic_system_info()

    print("=== System Report ===")
    for k, v in report.items():
        print(f"{k}: {v}")

    if not args.no_processes:
        print("\n=== Processes ===")
        print(_process_list())


if __name__ == "__main__":
    main()
