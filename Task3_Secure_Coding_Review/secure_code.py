# =====================================================
# Simple Login System (Secure Version)
# CodeAlpha Cyber Security Internship - Task 3
# =====================================================

import hashlib


def hash_password(password):
    """Convert a password into a SHA-256 hash."""
    return hashlib.sha256(password.encode()).hexdigest()



USERNAME = "admin"
PASSWORD_HASH = hash_password("admin123")


print("Welcome to Secure Login System")

MAX_ATTEMPTS = 3

for attempt in range(MAX_ATTEMPTS):

    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    # Hash the entered password
    entered_password_hash = hash_password(password)

    # Compare username and hashed password
    if username == USERNAME and entered_password_hash == PASSWORD_HASH:

        print("\nLogin Successful!")
        print("Welcome Admin")
        break

    else:

        remaining = MAX_ATTEMPTS - attempt - 1

        if remaining > 0:
            print(f"\nInvalid username or password.")
            print(f"Remaining Attempts: {remaining}")

        else:
            print("\nAccount temporarily locked.")
            print("Please contact the administrator.")

else:
    print("\nAccess Denied.")