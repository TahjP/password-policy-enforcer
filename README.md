# Password Policy Enforcer

A tiny Python CLI tool that checks password strength and enforces basic security rules.

## Goal
- Demonstrate security fundamentals (password policy)
- Demonstrate basic automation (Python scripting)
- Produce clear, actionable feedback for users

## Planned Features
- Minimum length enforcement
- Uppercase/lowercase/number/special character checks
- Block common passwords
- Optional username/name containment check
- Strong password generator

## How to Run (coming soon)


## Manual Test Cases

The following test cases will be used to validate password policy enforcement.

### Should FAIL
- password123 (too common, no special character)
- Tahj123! (too short, contains name)
- aaaaAAAA11!! (repeated characters)

### Should PASS
- H3llo!ThisIsStrong
- Sup3r$ecureP@ssw0rd

## Current Policy
- Minimum length: 12 characters
- Requires uppercase letter
- Requires lowercase letter
- Requires number
- Requires special character
- No spaces allowed
- Blocks common passwords
- Optionally blocks passwords containing your name/username
- Flags repeated characters (4+ in a row)

## Usage
Run:
```powershell
python src\password_checker.py

## Example Output

### Failing password
Input:
- password123

Output:
- Password is too common. Choose something less predictable.
- Add at least 1 special character (e.g., ! @ # $).

### Passing password
Input:
- H3llo!ThisIsStrong

Output:
- Password meets the current policy.
