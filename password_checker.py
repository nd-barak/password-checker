"""Password strength checker."""

from getpass import getpass


def evaluate(password):
    """Return (level, tips). The level is Weak, Medium or Strong."""
    length = len(password)
    has_digit = any(c.isdigit() for c in password)
    has_uppercase = any(c.isupper() for c in password)
    has_symbol = any(not c.isalnum() and not c.isspace() for c in password)

    tips = []
    if length < 12:
        tips.append("Use at least 12 characters.")
    if not has_digit:
        tips.append("Add a digit.")
    if not has_uppercase:
        tips.append("Add an uppercase letter.")
    if not has_symbol:
        tips.append("Add a symbol (! ? @ # ...).")

    # One point per criterion met (True counts as 1, False as 0)
    score = sum([length >= 8, has_digit, has_uppercase, has_symbol])

    if length < 8 or score <= 2:
        level = "Weak"
    elif score == 3 or length < 12:
        level = "Medium"
    else:
        level = "Strong"

    return level, tips


def main():
    print("=== Password Checker ===")
    # getpass hides the input: nothing appears while you type
    password = getpass("Password (hidden input): ")

    level, tips = evaluate(password)
    print(f"\nStrength: {level}")
    for tip in tips:
        print(f"  - {tip}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped.")
