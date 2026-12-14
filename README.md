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

## Coming Soon

- Log file analyzer for failed logins
