import random
import string

def generate_unique_email():
    random_number = ''.join(random.choices(string.digits, k=3))
    prefix = f"Anna_Kiseleva_59_{random_number}"
    domain = "@gmail.com"
    return prefix + domain

def generate_password():
    return "password123" 
    