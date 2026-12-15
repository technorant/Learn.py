# Evaluate password strength, estimate entropy, and generate strong passwords.
# Practice: sets, math.log2, secrets module, and character classification.
import math
import secrets
import string


SPECIALS = "!@#$%^&*()-_=+[]{};:,.<>?/"


def evaluate_password(password):
    if not password:
        raise ValueError("Password cannot be empty.")
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in SPECIALS for c in password)
    pool = (26 if has_lower else 0) + (26 if has_upper else 0) + (10 if has_digit else 0) + (len(SPECIALS) if has_special else 0)
    pool = max(pool, 1)
    entropy = len(password) * math.log2(pool)
    if len(password) < 8 or entropy < 35:
        rating = "Weak"
    elif entropy < 60:
        rating = "Moderate"
    elif entropy < 80:
        rating = "Strong"
    else:
        rating = "Very Strong"
    return {
        "length": len(password),
        "entropy_bits": round(entropy, 1),
        "rating": rating,
        "missing": [
            label
            for label, present in [
                ("lowercase", has_lower),
                ("uppercase", has_upper),
                ("digits", has_digit),
                ("specials", has_special),
            ]
            if not present
        ],
    }


def generate_password(length=16):
    if not 8 <= length <= 64:
        raise ValueError("Length must be between 8 and 64.")
    alphabet = string.ascii_lowercase + string.ascii_uppercase + string.digits + SPECIALS
    required = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(SPECIALS),
    ]
    rest = [secrets.choice(alphabet) for _ in range(length - len(required))]
    chars = required + rest
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def main():
    print("Password Strength Checker - local entropy & policy evaluation.")
    while True:
        print("\n1. Check password\n2. Generate password\n3. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                report = evaluate_password(input("Enter password: "))
                print(f"Length: {report['length']}, Entropy: {report['entropy_bits']} bits, Rating: {report['rating']}")
                if report["missing"]:
                    print("Missing:", ", ".join(report["missing"]))
            elif choice == "2":
                length = int(input("Length (8-64): ").strip())
                print("Generated:", generate_password(length))
            elif choice == "3":
                break
            else:
                print("Choose an option from 1 to 3.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
