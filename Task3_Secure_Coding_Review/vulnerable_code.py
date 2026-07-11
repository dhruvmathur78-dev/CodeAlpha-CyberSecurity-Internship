# =====================================================
# Simple Login System (Vulnerable Version)
# CodeAlpha Cyber Security Internship - Task 3
# =====================================================

# Hardcoded credentials (Vulnerability 1)
USERNAME = "admin"
PASSWORD = "admin123"

# Unlimited information disclosure (Vulnerability 2)
print("Welcome to Secure Login System")

# Only 3 attempts
for attempt in range(3):

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    # Plain text password comparison (Vulnerability 3)
    if username == USERNAME and password == PASSWORD:

        print("\nLogin Successful!")
        print("Welcome Admin")

        break

    else:

        # Detailed error message (Vulnerability 4)
        print("Incorrect Username or Password!")

else:

    # No account lockout (Vulnerability 5)
    print("\nMaximum login attempts reached.")