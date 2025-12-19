from __future__ import annotations

import re
import secrets
import string
from dataclasses import dataclass

SPECIALS = r"""!@#$%^&*()-_=+[]{}|;:'",.<>?/`~"""

COMMON_PASSWORDS = {
    "password", "password123", "123456", "12345678", "qwerty", "letmein",
    "admin", "welcome", "iloveyou", "monkey", "football", "abc123",
    "111111", "000000", "dragon", "sunshine"
}


@dataclass(frozen=True)
class Policy:
    min_length: int = 12
    require_upper: bool = True
    require_lower: bool = True
    require_digit: bool = True
    require_special: bool = True
    forbid_spaces: bool = True
    block_common: bool = True
    block_username: bool = True
    block_repeats: bool = True


def normalize(value: str) -> str:
    return re.sub(r"\s+", "", value.strip().lower())


def generate_password(length: int = 16) -> str:
    if length < 12:
        length = 12

    alphabet = string.ascii_letters + string.digits + SPECIALS

    required = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.digits),
        secrets.choice(SPECIALS),
    ]

    remaining = [secrets.choice(alphabet) for _ in range(length - len(required))]
    chars = required + remaining
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def validate_password(password: str, policy: Policy, username: str | None = None) -> list[str]:
    violations: list[str] = []

    if policy.forbid_spaces and any(c.isspace() for c in password):
        violations.append("Password must not contain spaces.")

    if len(password) < policy.min_length:
        violations.append(f"Password must be at least {policy.min_length} characters.")

    if policy.require_upper and not any(c.isupper() for c in password):
        violations.append("Add at least 1 uppercase letter (A–Z).")

    if policy.require_lower and not any(c.islower() for c in password):
        violations.append("Add at least 1 lowercase letter (a–z).")

    if policy.require_digit and not any(c.isdigit() for c in password):
        violations.append("Add at least 1 number (0–9).")

    if policy.require_special and not any(c in SPECIALS for c in password):
        violations.append("Add at least 1 special character (e.g., ! @ # $).")

    if policy.block_common and normalize(password) in COMMON_PASSWORDS:
        violations.append("Password is too common. Choose something less predictable.")

    if policy.block_username and username:
        u = normalize(username)
        if u and u in normalize(password):
            violations.append("Password must not contain your name/username.")

    if policy.block_repeats and re.search(r"(.)\1\1\1", password):
        violations.append("Avoid repeated characters (e.g., 'aaaa').")

    return violations


def main() -> None:
    print("Password Policy Enforcer")

    while True:
        choice = input("\nChoose an option: (C)heck, (G)enerate, (Q)uit: ").strip().lower()

        if choice in {"q", "quit"}:
            print("Exiting.")
            return

        if choice in {"g", "gen", "generate"}:
            pw = generate_password()
            print("\nGenerated password:")
            print(pw)
            continue

        if choice in {"c", "check"}:
            username = input("Optional: enter your name/username (or press Enter to skip): ").strip() or None
            pw = input("Enter a password to check: ")

            violations = validate_password(pw, Policy(), username=username)
            if violations:
                print("\nFAIL: Fix the following:")
                for i, v in enumerate(violations, 1):
                    print(f"  {i}. {v}")
            else:
                print("\nPASS: Password meets the current policy.")
            continue

        print("Invalid option. Choose C, G, or Q.")



if __name__ == "__main__":
    main()
