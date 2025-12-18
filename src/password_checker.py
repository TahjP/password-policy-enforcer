def check_min_length(password: str, min_length: int = 12) -> str | None:
    """
    Returns an error message if the password is too short, otherwise None.
    """
    if len(password) < min_length:
        return f"Password must be at least {min_length} characters."
    return None


def main() -> None:
    print("Password Policy Enforcer")
    pw = input("Enter a password to check: ")

    error = check_min_length(pw, 12)
    if error:
        print(f"FAIL: {error}")
    else:
        print("PASS: Meets minimum length")


if __name__ == "__main__":
    main()
