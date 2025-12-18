SPECIALS = r"""!@#$%^&*()-_=+[]{}|;:'",.<>?/`~"""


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


def main() -> None:
    print("Password Policy Enforcer")
    pw = input("Enter a password to check: ")

    checks = [
        check_min_length(pw, 12),
        check_uppercase(pw),
        check_lowercase(pw),
        check_digit(pw),
        check_special(pw),
        check_no_spaces(pw),
    ]
    failures = [c for c in checks if c]

    if failures:
        print("FAIL:")
        for f in failures:
            print(f" - {f}")
    else:
        print("PASS: Meets current policy checks")


if __name__ == "__main__":
    main()
