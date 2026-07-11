# Security Findings

## Project

Simple Login System Code Review

---

## Vulnerability 1: Hardcoded Credentials

**Severity:** Critical

### Description

The application stores the username and password directly inside the source code.

### Risk

Anyone with access to the source code can immediately obtain valid login credentials.

### Recommendation

Store credentials securely and never hardcode passwords.

---

## Vulnerability 2: Plain Text Password

**Severity:** High

### Description

The password is stored in plain text instead of a hashed format.

### Risk

If the code or database is compromised, attackers can read the password directly.

### Recommendation

Store hashed passwords using a secure hashing algorithm such as SHA-256 or bcrypt.

---

## Vulnerability 3: Plain Text Password Comparison

**Severity:** Medium

### Description

The entered password is directly compared with the stored password.

### Risk

This is not considered secure and encourages poor password handling practices.

### Recommendation

Hash the entered password before comparison.

---

## Vulnerability 4: Weak Authentication Handling

**Severity:** Medium

### Description

The vulnerable application does not implement secure authentication practices.

### Risk

Attackers can repeatedly attempt to guess passwords.

### Recommendation

Implement login attempt limits, account lockout, logging, and multi-factor authentication.

---

## Security Improvements Implemented

- Password hashing using SHA-256
- Input validation
- Limited login attempts
- Improved authentication messages
- Cleaner and more secure code structure

---

## Conclusion

The secure implementation significantly improves the application's resistance against common authentication-related vulnerabilities and follows secure coding practices.