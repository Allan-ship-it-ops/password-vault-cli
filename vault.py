import secrets
import string

def generate_password(length: int = 16, use_symbols: bool = True) -> str:
    if length < 8:
        raise ValueError("Password length must be at least 8 characters.")

    alphabet = string.ascii_letters + string.digits
    if use_symbols:
        alphabet += "!@#$%^&*()-_=+"

    return "".join(secrets.choice(alphabet) for _ in range(length))

def check_strength(password: str) -> str:
    score = 0
    if len(password) >= 12:
        score += 1
    if any(c.islower() for c in password) and any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*()-_=+" for c in password):
        score += 1

    levels = {0: "Weak", 1: "Weak", 2: "Moderate", 3: "Strong", 4: "Very Strong"}
    return levels[score]

if __name__ == "__main__":
    print("=== Password Vault CLI ===")
    choice = input("1. Generate password | 2. Check password strength: ").strip()

    if choice == "1":
        raw_len = input("Length (default 16): ").strip()
        length = int(raw_len) if raw_len.isdigit() else 16
        symbols = input("Include symbols? (y/n, default y): ").strip().lower() != "n"
        pwd = generate_password(length, symbols)
        print(f"\nGenerated: {pwd}\nStrength:  {check_strength(pwd)}")
    elif choice == "2":
        pwd = input("Enter password to analyze: ")
        print(f"\nStrength: {check_strength(pwd)}")
    else:
        print("Invalid option.")
