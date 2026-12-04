
import re
from collections import defaultdict

LOG_FILE = "logs/sample_auth.log"
THRESHOLD = 5

failed_attempts = defaultdict(int)
successful_logins = defaultdict(int)

with open(LOG_FILE, "r") as file:
    for line in file:

        # Detect failed SSH login attempts
        if "Failed password" in line:
            match = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)

            if match:
                ip = match.group(1)
                failed_attempts[ip] += 1

        # Detect successful SSH login attempts
        elif "Accepted password" in line:
            match = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)

            if match:
                ip = match.group(1)
                successful_logins[ip] += 1

print("\n===== SSH BRUTE FORCE DETECTION =====")

print("\nFailed Login Attempts:")

for ip, count in sorted(failed_attempts.items()):
    print(f"{ip} : {count} failed attempts")

print("\nSuspicious IP Addresses:")

alerts_found = False

for ip, count in sorted(failed_attempts.items()):
    if count >= THRESHOLD:
        print(f"[ALERT] {ip} - {count} failed attempts")
        alerts_found = True

if not alerts_found:
    print("No IP exceeded the detection threshold.")

print("\nSuccessful SSH Logins:")

for ip, count in sorted(successful_logins.items()):
    print(f"{ip} : {count} successful login(s)")

print("\nIPs with both failed and successful logins:")

for ip in sorted(failed_attempts.keys() & successful_logins.keys()):
    print(f"[INVESTIGATE] {ip} - failed attempts followed by successful login")

print("\n===== INVESTIGATION COMPLETE =====")
