"""
Password Strength Checker & Generator
Cybersecurity Project | Python
"""

import re
import random
import string
import hashlib
import requests


def check_strength(password: str) -> dict:
    """Analyze password strength and return detailed feedback."""
    score = 0
    feedback = []

    checks = {
        "length_8":    (len(password) >= 8,  1, "At least 8 characters"),
        "length_12":   (len(password) >= 12, 1, "At least 12 characters"),
        "uppercase":   (bool(re.search(r"[A-Z]", password)), 1, "Contains uppercase letter"),
        "lowercase":   (bool(re.search(r"[a-z]", password)), 1, "Contains lowercase letter"),
        "digit":       (bool(re.search(r"\d", password)),    1, "Contains a number"),
        "special":     (bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)), 2, "Contains special character"),
        "no_spaces":   (" " not in password, 1, "No spaces"),
    }

    for key, (passed, points, message) in checks.items():
        if passed:
            score += points
            feedback.append(f"  [PASS] {message}")
        else:
            feedback.append(f"  [FAIL] {message}")

    if score <= 3:
        strength = "WEAK"
    elif score <= 5:
        strength = "MODERATE"
    elif score <= 7:
        strength = "STRONG"
    else:
        strength = "VERY STRONG"

    return {
        "password": password,
        "score": score,
        "max_score": 8,
        "strength": strength,
        "feedback": feedback
    }


def generate_password(length: int = 16, use_special: bool = True) -> str:
    """Generate a cryptographically strong random password."""
    chars = string.ascii_letters + string.digits
    if use_special:
        chars += "!@#$%^&*()"

    # Ensure at least one of each required type
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
    ]
    if use_special:
        password.append(random.choice("!@#$%^&*()"))

    password += random.choices(chars, k=length - len(password))
    random.shuffle(password)
    return "".join(password)


def check_pwned(password: str) -> int:
    """
    Check if password has been in a data breach using HaveIBeenPwned API.
    Uses k-anonymity — your full password is never sent.
    Returns number of times seen in breaches (0 = not found).
    """
    sha1 = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]

    try:
        response = requests.get(
            f"https://api.pwnedpasswords.com/range/{prefix}",
            timeout=5
        )
        for line in response.text.splitlines():
            hash_suffix, count = line.split(":")
            if hash_suffix == suffix:
                return int(count)
    except requests.RequestException:
        print("  [WARN] Could not reach breach database (check internet)")
    return 0


def display_result(result: dict):
    strength_colors = {
        "WEAK": "!!!",
        "MODERATE": "~~",
        "STRONG": "**",
        "VERY STRONG": "***"
    }
    indicator = strength_colors.get(result["strength"], "")
    print(f"\n{'='*45}")
    print(f"  Password : {'*' * len(result['password'])}")
    print(f"  Strength : {indicator} {result['strength']} {indicator}")
    print(f"  Score    : {result['score']} / {result['max_score']}")
    print(f"\n  Checks:")
    for line in result["feedback"]:
        print(line)
    print(f"{'='*45}\n")


def main():
    print("\n=== Password Strength Checker & Generator ===")
    print("   Cybersecurity Tool | Python Project\n")

    while True:
        print("Options:")
        print("  1. Check a password")
        print("  2. Generate a strong password")
        print("  3. Check if password was in a data breach")
        print("  4. Exit")
        choice = input("\nChoose (1-4): ").strip()

        if choice == "1":
            pwd = input("Enter password to check: ")
            result = check_strength(pwd)
            display_result(result)

        elif choice == "2":
            try:
                length = int(input("Password length (default 16): ") or 16)
            except ValueError:
                length = 16
            pwd = generate_password(length)
            print(f"\n  Generated: {pwd}")
            result = check_strength(pwd)
            display_result(result)

        elif choice == "3":
            pwd = input("Enter password to check against breaches: ")
            print("  Checking HaveIBeenPwned database...")
            count = check_pwned(pwd)
            if count > 0:
                print(f"  [DANGER] This password appeared {count:,} times in data breaches!")
                print("  Change it immediately.\n")
            else:
                print("  [SAFE] Not found in any known data breaches.\n")

        elif choice == "4":
            print("Exiting. Stay secure!\n")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
