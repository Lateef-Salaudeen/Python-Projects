"""Password Strength Checker

Checks a password for common weaknesses and shows a score with tips.
The password is typed in a hidden prompt. It is never saved or sent anywhere.
"""

import getpass
import string

COMMON_PASSWORDS = {
    "password", "password1", "passw0rd", "p@ssw0rd", "123456", "12345678",
    "123456789", "111111", "000000", "qwerty", "qwerty123", "abc123",
    "letmein", "welcome", "admin", "login", "iloveyou", "monkey",
    "dragon", "football",
}

SEQUENCES = [
    "abcdefghijklmnopqrstuvwxyz",
    "0123456789",
    "qwertyuiop",
    "asdfghjkl",
    "zxcvbnm",
]


def has_sequence(password, length=4):
    """Return True if the password has a run like abcd, 1234 or qwer."""
    lower = password.lower()
    for seq in SEQUENCES:
        for forward_or_back in (seq, seq[::-1]):
            for i in range(len(forward_or_back) - length + 1):
                if forward_or_back[i:i + length] in lower:
                    return True
    return False


def has_repeats(password, count=3):
    """Return True if the same character repeats `count` times in a row."""
    run = 1
    for i in range(1, len(password)):
        if password[i] == password[i - 1]:
            run += 1
            if run >= count:
                return True
        else:
            run = 1
    return False


def check_password(password):
    """Return (score, rating, tips) for a password. Score is 0 to 7."""
    tips = []

    if password.lower() in COMMON_PASSWORDS:
        return 0, "Very weak", ["This is a very common password. Pick a different one."]

    score = 0
    length = len(password)

    # Length
    if length >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters. 12 or more is better.")
    if length >= 12:
        score += 1
    elif length >= 8:
        tips.append("Make it 12 characters or longer.")
    if length >= 16:
        score += 1

    # Character types
    if any(c in string.ascii_lowercase for c in password):
        score += 1
    else:
        tips.append("Add lowercase letters.")
    if any(c in string.ascii_uppercase for c in password):
        score += 1
    else:
        tips.append("Add uppercase letters.")
    if any(c in string.digits for c in password):
        score += 1
    else:
        tips.append("Add numbers.")
    if any(c in string.punctuation for c in password):
        score += 1
    else:
        tips.append("Add symbols such as ! ? # or %.")

    # Patterns that make a password easier to guess
    if has_sequence(password):
        score -= 2
        tips.append("Avoid easy runs such as abcd, 1234 or qwer.")
    if has_repeats(password):
        score -= 2
        tips.append("Avoid repeating the same character, such as aaa.")

    score = max(score, 0)

    if score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Fair"
    elif score <= 6:
        rating = "Good"
    else:
        rating = "Strong"

    if rating != "Strong":
        tips.append("A long passphrase of 4 or more random words is easy to remember and hard to guess.")

    return score, rating, tips


def main():
    print("Password Strength Checker")
    print("Your password is hidden while you type and is not saved.\n")

    while True:
        password = getpass.getpass("Enter a password to check: ")
        if not password:
            print("Nothing entered.\n")
        else:
            score, rating, tips = check_password(password)
            print(f"\nScore:  {score} out of 7")
            print(f"Rating: {rating}")
            if tips:
                print("Tips:")
                for tip in tips:
                    print(f"  - {tip}")
            print()

        again = input("Check another password? (y/n): ").strip().lower()
        if again != "y":
            break
        print()


if __name__ == "__main__":
    main()
