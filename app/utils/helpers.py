import hashlib

def generate_hash(text):

    return hashlib.md5(
        text.encode()
    ).hexdigest()