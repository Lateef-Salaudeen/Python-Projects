"""Failed Login Analyzer

Reads a Linux SSH log file (like /var/log/auth.log), counts failed password
attempts, and shows which IP addresses and usernames were tried the most.
IP addresses with many failures are flagged for review.

Usage:
    python failed_login_analyzer.py sample_auth.log
    python failed_login_analyzer.py sample_auth.log --threshold 3
"""

import argparse
import re
import sys
from collections import Counter

# Matches lines such as:
# Dec 10 03:12:01 server sshd[1234]: Failed password for invalid user admin from 203.0.113.45 port 51022 ssh2
FAILED_PATTERN = re.compile(
    r"Failed password for (?:invalid user )?(?P<user>\S+) "
    r"from (?P<ip>\d{1,3}(?:\.\d{1,3}){3}) port \d+"
)


def analyze(path):
    """Read the log file and return counters for IPs and usernames."""
    ip_counts = Counter()
    user_counts = Counter()
    total = 0

    with open(path, "r", encoding="utf-8", errors="replace") as log_file:
        for line in log_file:
            match = FAILED_PATTERN.search(line)
            if match:
                total += 1
                ip_counts[match.group("ip")] += 1
                user_counts[match.group("user")] += 1

    return total, ip_counts, user_counts


def attempts(count):
    """Return '1 attempt' or '5 attempts'."""
    return f"{count} attempt" + ("" if count == 1 else "s")


def print_report(total, ip_counts, user_counts, threshold, top=5):
    print("Failed Login Report")
    print("=" * 40)
    print(f"Total failed attempts: {total}")
    print(f"Different IP addresses: {len(ip_counts)}")
    print(f"Different usernames tried: {len(user_counts)}")

    print(f"\nTop {top} IP addresses")
    for ip, count in ip_counts.most_common(top):
        print(f"  {ip:<18} {attempts(count)}")

    print(f"\nTop {top} usernames tried")
    for user, count in user_counts.most_common(top):
        print(f"  {user:<18} {attempts(count)}")

    flagged = [(ip, c) for ip, c in ip_counts.most_common() if c >= threshold]
    print(f"\nIP addresses with {threshold} or more failed attempts")
    if flagged:
        for ip, count in flagged:
            print(f"  FLAGGED  {ip:<18} {attempts(count)}")
        print("\nNext steps: check if these IPs are expected, then consider")
        print("blocking them in the firewall and turning on a tool such as fail2ban.")
    else:
        print("  None. No IP address reached the threshold.")


def main():
    parser = argparse.ArgumentParser(description="Count failed SSH logins in a log file.")
    parser.add_argument("logfile", help="path to the log file, for example sample_auth.log")
    parser.add_argument("--threshold", type=int, default=5,
                        help="flag IPs with at least this many failures (default 5)")
    args = parser.parse_args()

    try:
        total, ip_counts, user_counts = analyze(args.logfile)
    except FileNotFoundError:
        print(f"File not found: {args.logfile}")
        sys.exit(1)
    except PermissionError:
        print(f"No permission to read: {args.logfile}")
        sys.exit(1)

    if total == 0:
        print("No failed password attempts found in this file.")
        return

    print_report(total, ip_counts, user_counts, args.threshold)


if __name__ == "__main__":
    main()
