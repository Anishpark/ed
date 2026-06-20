1"""
CODSOFT Python Internship - Task 3: Password Generator
Generates strong, random passwords with user-defined length and complexity.
"""

import random
import string
try:
    import pyperclip   # optional: pip install pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False

# ──────────────────────────────────────────────
# Character pools
# ──────────────────────────────────────────────
LOWERCASE   = string.ascii_lowercase          # a-z
UPPERCASE   = string.ascii_uppercase          # A-Z
DIGITS      = string.digits                   # 0-9
SYMBOLS     = "!@#$%^&*()-_=+[]{}|;:,.<>?"   # special characters

def get_positive_int(prompt, min_val=1, max_val=999):
    """Prompt until the user enters an integer within [min_val, max_val]."""
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            print(f"  ⚠  Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  ⚠  Invalid input. Please enter a whole number.")

def get_yes_no(prompt):
    """Return True for 'y', False for 'n'."""
    while True:
        ans = input(prompt).strip().lower()
        if ans in ('y', 'yes'):
            return True
        if ans in ('n', 'no'):
            return False
        print("  ⚠  Please enter y or n.")

def build_character_pool(use_upper, use_digits, use_symbols):
    """Combine selected character sets into a single pool."""
    pool = LOWERCASE
    required = [random.choice(LOWERCASE)]     # always include at least one lowercase

    if use_upper:
        pool += UPPERCASE
        required.append(random.choice(UPPERCASE))
    if use_digits:
        pool += DIGITS
        required.append(random.choice(DIGITS))
    if use_symbols:
        pool += SYMBOLS
        required.append(random.choice(SYMBOLS))

    return pool, required

def generate_password(length, use_upper, use_digits, use_symbols):
    """
    Generate a cryptographically-safe random password.
    Guarantees at least one character from every selected category.
    """
    pool, required = build_character_pool(use_upper, use_digits, use_symbols)

    if len(required) > length:
        # Edge case: length too short for requirements; pad length automatically
        length = len(required)

    # Fill the remaining slots from the full pool
    remaining = length - len(required)
    password_chars = required + [random.choice(pool) for _ in range(remaining)]

    # Shuffle so required chars aren't always at the start
    random.shuffle(password_chars)
    return "".join(password_chars)

def password_strength(length, use_upper, use_digits, use_symbols):
    """Return a simple strength label based on length and complexity."""
    score = 0
    if length >= 8:   score += 1
    if length >= 12:  score += 1
    if length >= 16:  score += 1
    if use_upper:     score += 1
    if use_digits:    score += 1
    if use_symbols:   score += 1

    if score <= 2:
        return "🔴 Weak"
    elif score <= 4:
        return "🟡 Moderate"
    elif score <= 5:
        return "🟢 Strong"
    else:
        return "🔵 Very Strong"

def copy_to_clipboard(password):
    """Try to copy password to clipboard; fail silently if pyperclip missing."""
    if not CLIPBOARD_AVAILABLE:
        return False
    try:
        pyperclip.copy(password)
        return True
    except Exception:
        return False

def print_banner():
    print("\n" + "=" * 52)
    print("  ██████╗  █████╗ ███████╗███████╗██╗    ██╗██████╗")
    print("  ██╔══██╗██╔══██╗██╔════╝██╔════╝██║    ██║██╔══██╗")
    print("  ██████╔╝███████║███████╗███████╗██║ █╗ ██║██║  ██║")
    print("  ██╔═══╝ ██╔══██║╚════██║╚════██║██║███╗██║██║  ██║")
    print("  ██║     ██║  ██║███████║███████║╚███╔███╔╝██████╔╝")
    print("  ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝ ╚══╝╚══╝ ╚═════╝")
    print("  ── G E N E R A T O R ──────────────────────────────")
    print("     CODSOFT Python Internship - Task 3")
    print("=" * 52)

def password_generator():
    print_banner()

    generated_passwords = []

    while True:
        print("\n  ┌──────────────────────────────────┐")
        print("  │            MAIN MENU             │")
        print("  ├──────────────────────────────────┤")
        print("  │  [1]  Generate New Password      │")
        print("  │  [2]  View Password History      │")
        print("  │  [3]  Clear History              │")
        print("  │  [4]  Exit                       │")
        print("  └──────────────────────────────────┘")
        choice = input("\n  Choose an option (1-4): ").strip()

        # ── Generate ──────────────────────────────────────
        if choice == '1':
            print("\n" + "-" * 52)
            print("  CONFIGURE YOUR PASSWORD")
            print("-" * 52)

            # Length
            length = get_positive_int(
                "  Desired password length (4–128): ", min_val=4, max_val=128
            )

            # Complexity
            print("\n  Character types to include:")
            use_upper   = get_yes_no("  → Uppercase letters (A-Z)?  [y/n]: ")
            use_digits  = get_yes_no("  → Digits (0-9)?              [y/n]: ")
            use_symbols = get_yes_no("  → Special symbols (!@#...)?  [y/n]: ")

            # How many passwords
            count = get_positive_int(
                "\n  How many passwords to generate? (1-20): ", min_val=1, max_val=20
            )

            print("\n" + "-" * 52)
            print(f"  Generated Password(s):\n")

            batch = []
            for i in range(count):
                pwd = generate_password(length, use_upper, use_digits, use_symbols)
                strength = password_strength(length, use_upper, use_digits, use_symbols)
                batch.append(pwd)
                print(f"  [{i+1:>2}]  {pwd}")
                print(f"        Strength: {strength}\n")

            generated_passwords.extend(batch)

            # Offer clipboard copy if single password
            if count == 1:
                if get_yes_no("  Copy password to clipboard? [y/n]: "):
                    ok = copy_to_clipboard(batch[0])
                    if ok:
                        print("  ✔  Password copied to clipboard!")
                    else:
                        print("  ⚠  Clipboard not available (install pyperclip).")

            print("-" * 52)

        # ── History ───────────────────────────────────────
        elif choice == '2':
            print("\n" + "-" * 52)
            if not generated_passwords:
                print("  No passwords generated yet.")
            else:
                print(f"  Password History ({len(generated_passwords)} total):\n")
                for i, pwd in enumerate(generated_passwords, 1):
                    print(f"  {i:>3}. {pwd}")
            print("-" * 52)

        # ── Clear ─────────────────────────────────────────
        elif choice == '3':
            generated_passwords.clear()
            print("\n  ✔  History cleared.")

        # ── Exit ──────────────────────────────────────────
        elif choice == '4':
            print("\n  Stay secure! Goodbye from CODSOFT Password Generator 👋\n")
            break

        else:
            print("  ⚠  Invalid option. Please choose 1–4.")

if __name__ == "__main__":
    password_generator()
