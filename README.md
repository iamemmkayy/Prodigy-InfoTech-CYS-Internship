# Caesar Cipher Implementation in Python

A comprehensive implementation of the Caesar Cipher encryption algorithm with both encryption and decryption capabilities.

## Features

- **Encryption**: Convert plain text to cipher text using a specified shift value
- **Decryption**: Convert cipher text back to plain text using the same shift value
- **Case Preservation**: Maintains uppercase and lowercase letters
- **Non-alphabetic Handling**: Leaves numbers, punctuation, and symbols unchanged
- **Interactive Mode**: Command-line interface for easy use
- **Testing**: Comprehensive test cases and brute force decryption demonstration

## Files

- `caesar_cipher.py` - Main implementation with encryption/decryption functions
- `test_caesar_cipher.py` - Test cases and demonstration scripts
- `README.md` - This documentation file

## How to Use

### Interactive Mode

Run the main program:

```bash
python caesar_cipher.py
```

### Direct Function Calls

```python
from caesar_cipher import caesar_encrypt, caesar_decrypt

# Encrypt text
encrypted = caesar_encrypt("HELLO WORLD", 3)
print(encrypted)  # Output: KHOOR ZRUOG

# Decrypt text
decrypted = caesar_decrypt("KHOOR ZRUOG", 3)
print(decrypted)  # Output: HELLO WORLD
```

### Run Tests

```bash
python test_caesar_cipher.py
```

## Algorithm Details

The Caesar Cipher works by shifting each letter in the plaintext by a fixed number of positions down or up the alphabet. For example, with a shift of 3:

- A → D
- B → E
- ...
- X → A
- Y → B
- Z → C

### Mathematical Representation

For encryption:

```
E(x) = (x + shift) mod 26
```

For decryption:

```
D(x) = (x - shift) mod 26
```

Where `x` is the position of the letter in the alphabet (0-25).

## Security Note

The Caesar Cipher is a very weak encryption method and should not be used for securing sensitive information. It's easily broken through:

- Brute force attacks (only 25 possible shifts)
- Frequency analysis
- Known plaintext attacks

This implementation is intended for educational purposes only.

## Examples

### Basic Usage

```python
text = "Hello, World!"
shift = 5

encrypted = caesar_encrypt(text, shift)  # "Mjqqt, Btwqi!"
decrypted = caesar_decrypt(encrypted, shift)  # "Hello, World!"
```

### Brute Force Attack

The test file includes a brute force decryption function that tries all 25 possible shifts to crack the cipher.

## Requirements

- Python 3.6 or higher
- No external dependencies

## License

This project is open source and available under the MIT License.
