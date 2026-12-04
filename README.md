<<<<<<< HEAD

# Linux SSH Brute Force Detection

## Project Overview
A beginner-friendly SOC Analyst project that detects
suspicious SSH login attempts using Linux authentication
logs and Python automation.

## Objectives
- Analyse Linux authentication logs.
- Identify repeated failed SSH login attempts.
- Extract suspicious source IP addresses.
- Detect successful SSH logins.
- Generate alerts based on configurable thresholds.

## Technologies Used
- Ubuntu Linux 24.04
- Python 3
- Bash
- Linux Authentication Logs
- Regular Expressions

## Project Structure
```text
SSH-Brute-Force-Detection/
├── logs/
│   └── sample_auth.log
├── scripts/
│   └── ssh_detector.py
├── reports/
├── screenshots/
└── README.md
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/dev-1708/SSH-Brute-Force-Detection.git
```

Navigate into the project:

```bash
cd SSH-Brute-Force-Detection
```

Execute the detection script:

```bash
python3 scripts/ssh_detector.py
```

## Detection Logic
The Python script:
1. Reads authentication logs.
2. Extracts source IP addresses.
3. Counts failed login attempts.
4. Detects suspicious IP addresses.
5. Identifies IPs with failed and successful logins.

Default detection threshold: 5 failed attempts.

## Learning Outcomes
- Linux log investigation
- SSH authentication monitoring
- Python automation
- Basic threat detection
- SOC incident investigation

## Disclaimer
This project uses synthetic authentication logs
for educational and defensive security purposes.
=======
# SSH-Brute-Force-Detection
>>>>>>> f2599865edd582c560895fca4a13f5a984f2029f
