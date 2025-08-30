def caesar_encrypt(text, shift):
    """
    Encrypts text using Caesar Cipher algorithm
    
    Args:
        text (str): The text to encrypt
        shift (int): The number of positions to shift each character
    
    Returns:
        str: The encrypted text
    """
    result = ""
    
    for char in text:
        if char.isalpha():
            # Determine the base (A for uppercase, a for lowercase)
            base = ord('A') if char.isupper() else ord('a')
            # Shift the character and wrap around the alphabet
            shifted_char = chr((ord(char) - base + shift) % 26 + base)
            result += shifted_char
        else:
            # Keep non-alphabetic characters unchanged
            result += char
    
    return result


def caesar_decrypt(text, shift):
    """
    Decrypts text using Caesar Cipher algorithm
    
    Args:
        text (str): The text to decrypt
        shift (int): The number of positions to shift back each character
    
    Returns:
        str: The decrypted text
    """
    # Decryption is just encryption with negative shift
    return caesar_encrypt(text, -shift)


def main():
    """Main function to demonstrate Caesar Cipher functionality"""
    print("=== Caesar Cipher Implementation ===")
    print()
    
    while True:
        print("Choose an option:")
        print("1. Encrypt text")
        print("2. Decrypt text")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            text = input("Enter text to encrypt: ")
            try:
                shift = int(input("Enter shift value: "))
                encrypted = caesar_encrypt(text, shift)
                print(f"Encrypted text: {encrypted}")
            except ValueError:
                print("Please enter a valid integer for shift value.")
        
        elif choice == '2':
            text = input("Enter text to decrypt: ")
            try:
                shift = int(input("Enter shift value: "))
                decrypted = caesar_decrypt(text, shift)
                print(f"Decrypted text: {decrypted}")
            except ValueError:
                print("Please enter a valid integer for shift value.")
        
        elif choice == '3':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")
        
        print("-" * 40)


if __name__ == "__main__":
    main()
