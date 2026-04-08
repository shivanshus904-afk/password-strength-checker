# 🔐 Password Strength Checker & Generator

This project checks how strong a password is and can also generate secure passwords and checks if your password has appeared in known data breaches using the **HaveIBeenPwned** API.

## 🚀 Features

- ✅ Password strength analysis (Weak / Moderate / Strong / Very Strong)
- ✅ Secure random password generator
- ✅ Data breach checker using HaveIBeenPwned API (k-anonymity — your password is never sent)
- ✅ Detailed feedback on what makes a password weak or strong

## 🛠️ Tech Stack

- Python 3.x
- `requests` library
- `hashlib` (built-in)
- HaveIBeenPwned API

## 📦 Installation

```bash
git clone https://github.com/YOUR_USERNAME/password-strength-checker.git
cd password-strength-checker
pip install requests
python password_checker.py
```

## 📸 Demo

```
=== Password Strength Checker & Generator ===

Options:
  1. Check a password
  2. Generate a strong password
  3. Check if password was in a data breach
  4. Exit

Choose (1-4): 2
  Generated: K#9mPqX!nR2vLw4@

  Strength : *** VERY STRONG ***
  Score    : 8 / 8
```

## 🔒 Security Note

The breach check uses **k-anonymity**: only the first 5 characters of the SHA-1 hash are sent to the API. Your actual password never leaves your machine.

## 💡 What I Learned

- Learned how password strength checking works
- Understood basics of cybersecurity practices
- Improved Python logic building

## 🚧 Challenges Faced

- Difficulty in writing regex for password validation
- Took time to handle edge cases

## 📄 License

MIT License — free to use and modify.

---
*Built while learning cybersecurity and cloud concepts*
