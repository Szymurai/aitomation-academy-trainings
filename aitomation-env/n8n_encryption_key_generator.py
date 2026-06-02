#!/usr/bin/env python3
"""Generate a random encryption key for n8n (the N8N_ENCRYPTION_KEY variable)."""

import secrets


def generate_encryption_key(num_bytes: int = 32) -> str:
    """Return a secure random key as a hex string (defaults to 32 bytes = 256 bits)."""
    return secrets.token_hex(num_bytes)


if __name__ == "__main__":
    key = generate_encryption_key()
    print("Your n8n encryption key:")
    print(key)
    print()
    print("Add it to your n8n environment variables:")
    print(f"N8N_ENCRYPTION_KEY={key}")
