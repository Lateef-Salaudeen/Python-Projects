# Python Projects

Small Python tools that I build while learning IT, networking and cybersecurity.

## Projects

### 1. Subnet Calculator (`subnet_calculator.py`)

A command-line tool that takes an IP address with a prefix and shows:

- Network address
- Subnet mask
- Broadcast address
- First and last usable host
- Number of usable hosts

**How to run it**

1. Install Python 3.
2. Download `subnet_calculator.py`.
3. Open a terminal in the same folder and run:

   python subnet_calculator.py

4. Enter an address like `192.168.1.10/24`.

**Example output**

```
Network address:   192.168.1.0
Subnet mask:       255.255.255.0
Broadcast address: 192.168.1.255
First usable host: 192.168.1.1
Last usable host:  192.168.1.254
Usable hosts:      254
```

### 2. Password Strength Checker (`password_strength_checker.py`)

A command-line tool that checks a password and gives a score out of 7, a rating (Very weak, Weak, Fair, Good or Strong) and tips to improve it.

It checks:

- Length (8, 12 and 16 or more characters)
- Lowercase, uppercase, numbers and symbols
- Very common passwords
- Easy runs such as `abcd`, `1234` or `qwer`
- Repeated characters such as `aaa`

The password is typed in a hidden prompt. It is never saved or sent anywhere.

**How to run it**

1. Install Python 3.
2. Download `password_strength_checker.py`.
3. Open a terminal in the same folder and run:

   python password_strength_checker.py

4. Type a password when asked. You will see the score, rating and tips.

### 3. Failed Login Analyzer (`failed_login_analyzer.py`)

A command-line tool that reads a Linux SSH log file (like `/var/log/auth.log`) and shows:

- Total failed password attempts
- The IP addresses with the most failures
- The usernames that were tried the most
- IP addresses flagged for review when they pass a set number of failures (default 5)

`sample_auth.log` is a made-up log file for testing. It uses example IP addresses reserved for documentation, not real ones.

**How to run it**

1. Install Python 3.
2. Download `failed_login_analyzer.py` and `sample_auth.log`.
3. Open a terminal in the same folder and run:

   python failed_login_analyzer.py sample_auth.log

4. To flag IPs with 3 or more failures, add the threshold:

   python failed_login_analyzer.py sample_auth.log --threshold 3

**Example output**

```
Failed Login Report
========================================
Total failed attempts: 17
Different IP addresses: 4
Different usernames tried: 9

Top 5 IP addresses
  203.0.113.45       8 attempts
  198.51.100.23      6 attempts
  198.51.100.99      2 attempts
  192.0.2.77         1 attempt
```

**What I do with the result**

I check whether flagged IPs are expected. If not, I consider blocking them in the firewall and using a tool such as fail2ban.
