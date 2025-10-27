def caesar_cipher(text, shift, mode):
    """
    Encrypts or decrypts text using the Caesar Cipher.

    Args:
        text (str): The input text to be encrypted or decrypted.
        shift (int): The number of positions to shift the letters.
        mode (str): 'encrypt' for encryption, 'decrypt' for decryption.

    Returns:
        str: The encrypted or decrypted text.
    """
    result = ""
    if mode == 'decrypt':
        shift = -shift  # Reverse the shift for decryption

    for char in text:
        if char.isalpha():  # Process only alphabetic characters
            start = ord('a') if char.islower() else ord('A')
            shifted_char = chr((ord(char) - start + shift) % 26 + start)
            result += shifted_char
        else:
            result += char  # Keep non-alphabetic characters unchanged
    return result

# Example Usage
message = "Hello World!"
key = 3

# Encryption
encrypted_message = caesar_cipher(message, key, 'encrypt')
print(f"Original Message: {message}")
print(f"Encrypted Message: {encrypted_message}")

# Decryption
decrypted_message = caesar_cipher(encrypted_message, key, 'decrypt')
print(f"Decrypted Message: {decrypted_message}")
