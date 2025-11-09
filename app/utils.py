import string
import random

def generate_short_code(length=6)-> str:
    """Generate a random short code consisting of letters and digits."""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))


if __name__ == "__main__":
    # Example usage
    for _ in range(5): 
        print("Generated short code:", generate_short_code())