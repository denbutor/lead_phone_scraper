import re

def extract_domain_from_email(email):
    if not email or "@" not in email:
        return None
    domain = email.split("@")[-1]
    common_domains = ["gmail.com", "outlook.com", "yahoo.com", "hotmail.com"]
    return domain if domain not in common_domains else None

def clean_phone_number(phone_str):
    if not phone_str:
        return ""
    return re.sub(r'\D', '', str(phone_str))