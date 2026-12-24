import re

def email(s):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s.]+\.[a-zA-Z]{2,}", s))

def password(s):
    return len(s) > 8 and any(c.isdigit() for c in s)

def phone(s):
    return bool(re.fullmatch(r"\+380[0-9]{9}", s))
