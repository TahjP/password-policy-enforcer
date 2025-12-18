import re

SPECIALS = r"""!@#$%^&*()-_=+[]{}|;:'",.<>?/`~"""

COMMON_PASSWORDS = {
    "password", "password123", "123456", "12345678", "qwerty", "letmein",
    "admin", "welcome", "iloveyou", "monkey", "football", "abc123",
    "111111", "000000", "dragon", "sunshine"
}


def normalize(value: str) -> str:
    return re.sub(r"\s+", "", value.strip().lower())


def check_min_length(password: str, min_length: int = 12) -> str | None:
    if len(password) < min_length:
        return f"Password must be at least {min_length} characters."
    return None


def check_uppercase(password: str) -> str | None:
    if not any(c.isupper() for c in password):
        return "Add at least 1 uppercase letter (A–Z)."
    return None


def check_lowercase(password: str) -> str | None:
    if not any(c.islower() for c in password):
        return "Add at least 1 lowercase letter (a–z)."
    return None


def check_digit(password: str) -> str | None:
    if not any(c.isdigit() for c in password):
        return "Add at least 1 number (0–9)."
    return None


def check_special(password: str) -> str | None:
    if not any(c in SPECIALS for c in password):
        return "Add at least 1 special character (e.g., ! @ # $)."
    return None


def check_no_spaces(password: str) -> str | None:
    if any(c.isspace() for c in password):
        return "Password must not contain spaces."
    return None


def check_not_common(password: str) -> str | None:
    if normalize(password) in COMMON_PASSWORDS:
        return "Password is too common. Choose something less predictable."
    return None


def check_not_contain_username(password: str, username: str | None) -> str | None:
    if not username:
        return None
    u = normalize(username)
    if u and u in normalize(password):
        return "Password must not contain your name/username."
    return None


def check_no_repeated_chars(password: str) -> str | None:
    if re.search(r"(.)\1\1\1", password):
        return "Avoid repeated characters (e.g., 'aaaa')."
    return None


def validate_password(password: str, username: str | None = None) -> list[str]:
    checks = [
        check_min_length(password, 12),
        check_uppercase(password),
        check_lowercase(password),
        check_digit(password),
        check_special(password),
        check_no_spaces(password),
        check_not_common(password),
        check_not_contain_username(password, username),
        check_no_repeated_chars(password),
    ]
    return [c for c in checks if c]


def main() -> None:
    print("Password Policy Enforcer")
    username = input("Optional: enter your name/username (or press Enter to skip): ").strip() or None
    pw = input("Enter a password to check: ")

    violations = validate_password(pw, username=username)

    if violations:
        print("\nFAIL: Fix the following:")
        for i, v in enumerate(violations, 1):
            print(f"  {i}. {v}")
    else:
        print("\nPASS: Password meets the current policy.")


if __name__ == "__main__":
    main()
