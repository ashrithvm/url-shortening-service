import string
import random

def generate_short_code(length=6)-> str:
    """Generate a random short code consisting of letters and digits."""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))


def generate_unique_short_code(db, length=6) -> str:
    from .crud import get_url_by_short_code
    
    while True:
        short_code = generate_short_code(length)
        if not get_url_by_short_code(db, short_code):
            return short_code