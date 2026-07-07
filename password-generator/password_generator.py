"""
Builds random passwords you can actually trust. Uses the `secrets` module
(cryptographically secure) instead of `random`, and guarantees at least one
character from every category you enable.
"""
import secrets
import string


def generate_password(length=16, digits=True, symbols=True, uppercase=True):
    pool = list(string.ascii_lowercase)
    required = [secrets.choice(string.ascii_lowercase)]

    if uppercase:
        pool += string.ascii_uppercase
        required.append(secrets.choice(string.ascii_uppercase))
    if digits:
        pool += string.digits
        required.append(secrets.choice(string.digits))
    if symbols:
        pool += "!@#$%^&*()-_=+[]{};:,.<>?"
        required.append(secrets.choice("!@#$%^&*()-_=+[]{};:,.<>?"))

    if length < len(required):
        raise ValueError(f"Length must be at least {len(required)}")

    password = required + [secrets.choice(pool) for _ in range(length - len(required))]
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


if __name__ == "__main__":
    try:
        length = int(input("Password length (default 16): ") or 16)
    except ValueError:
        length = 16
    digits = input("Include digits? (Y/n): ").strip().lower() != "n"
    symbols = input("Include symbols? (Y/n): ").strip().lower() != "n"
    upper = input("Include uppercase? (Y/n): ").strip().lower() != "n"

    print("\nYour password:", generate_password(length, digits, symbols, upper))
