import random
import string

def generate_password(length=12, use_special_chars=True):
    # Define character sets
    lower_case = string.ascii_lowercase
    upper_case = string.ascii_uppercase
    digits = string.digits
    special_chars = string.punctuation if use_special_chars else ""
    
    # Combine all character sets
    all_chars = lower_case + upper_case + digits + special_chars
    
    # Generate the password
    password = ''.join(random.choice(all_chars) for _ in range(length))
    
    return password

# Example usage
password = generate_password(16)
print("Generated Password:", password)



import secrets
import string

def generate_secure_password(length=12, use_special_chars=True):
    # Define character sets
    lower_case = string.ascii_lowercase
    upper_case = string.ascii_uppercase
    digits = string.digits
    special_chars = string.punctuation if use_special_chars else ""
    
    # Combine all character sets
    all_chars = lower_case + upper_case + digits + special_chars
    
    # Generate the password securely
    password = ''.join(secrets.choice(all_chars) for _ in range(length))
    
    return password

# Example usage
secure_password = generate_secure_password(16)
print("Generated Secure Password:", secure_password)



import secrets
import string

def generate_strong_password(length=12):
    # Define character sets
    lower_case = string.ascii_lowercase
    upper_case = string.ascii_uppercase
    digits = string.digits
    special_chars = string.punctuation
    
    # Ensure at least one character from each category is present
    password = [
        secrets.choice(lower_case),
        secrets.choice(upper_case),
        secrets.choice(digits),
        secrets.choice(special_chars)
    ]
    
    # Fill the rest of the password length with random choices from all categories
    all_chars = lower_case + upper_case + digits + special_chars
    password += [secrets.choice(all_chars) for _ in range(length - 4)]
    
    # Shuffle the password to make it more random
    secrets.SystemRandom().shuffle(password)
    
    # Join the password list into a string
    return ''.join(password)

# Example usage
strong_password = generate_strong_password(16)
print("Generated Strong Password:", strong_password)
