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
