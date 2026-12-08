"""Core Caesar Cipher logic.

Educational implementation only. Caesar Cipher is not secure for real-world
confidentiality because its key space is very small.
"""

def encrypt(message: str, shift: int) -> str:
    """Encrypt alphabetic characters by shifting them forward."""
    shift %= 26
    result = []

    for char in message:
        if "A" <= char <= "Z":
            result.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        elif "a" <= char <= "z":
            result.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        else:
            result.append(char)

    return "".join(result)


def decrypt(message: str, shift: int) -> str:
    """Decrypt a Caesar Cipher message using the same shift value."""
    return encrypt(message, -shift)
