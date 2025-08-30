from caesar_cipher import caesar_encrypt, caesar_decrypt

def test_caesar_cipher():
    """Test function to demonstrate Caesar Cipher functionality"""
    print("=== Caesar Cipher Test Cases ===")
    print()
    
    # Test case 1: Basic encryption and decryption
    print("Test 1: Basic encryption and decryption")
    original_text = "HELLO WORLD"
    shift = 3
    encrypted = caesar_encrypt(original_text, shift)
    decrypted = caesar_decrypt(encrypted, shift)
    print(f"Original: {original_text}")
    print(f"Encrypted (shift {shift}): {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Test passed: {decrypted == original_text}")
    print()
    
    # Test case 2: Mixed case and punctuation
    print("Test 2: Mixed case and punctuation")
    original_text = "Hello, World! 123"
    shift = 5
    encrypted = caesar_encrypt(original_text, shift)
    decrypted = caesar_decrypt(encrypted, shift)
    print(f"Original: {original_text}")
    print(f"Encrypted (shift {shift}): {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Test passed: {decrypted == original_text}")
    print()
    
    # Test case 3: Negative shift
    print("Test 3: Negative shift")
    original_text = "Python Programming"
    shift = -4
    encrypted = caesar_encrypt(original_text, shift)
    decrypted = caesar_decrypt(encrypted, shift)
    print(f"Original: {original_text}")
    print(f"Encrypted (shift {shift}): {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Test passed: {decrypted == original_text}")
    print()
    
    # Test case 4: Large shift (wraps around alphabet)
    print("Test 4: Large shift (wraps around alphabet)")
    original_text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    shift = 30  # Equivalent to shift 4 (30 % 26 = 4)
    encrypted = caesar_encrypt(original_text, shift)
    decrypted = caesar_decrypt(encrypted, shift)
    print(f"Original: {original_text}")
    print(f"Encrypted (shift {shift}): {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Test passed: {decrypted == original_text}")
    print()
    
    # Test case 5: Lowercase only
    print("Test 5: Lowercase only")
    original_text = "abcdefghijklmnopqrstuvwxyz"
    shift = 7
    encrypted = caesar_encrypt(original_text, shift)
    decrypted = caesar_decrypt(encrypted, shift)
    print(f"Original: {original_text}")
    print(f"Encrypted (shift {shift}): {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Test passed: {decrypted == original_text}")
    print()
    
    # Test case 6: Empty string
    print("Test 6: Empty string")
    original_text = ""
    shift = 10
    encrypted = caesar_encrypt(original_text, shift)
    decrypted = caesar_decrypt(encrypted, shift)
    print(f"Original: '{original_text}'")
    print(f"Encrypted (shift {shift}): '{encrypted}'")
    print(f"Decrypted: '{decrypted}'")
    print(f"Test passed: {decrypted == original_text}")
    print()


def brute_force_decrypt(encrypted_text):
    """
    Attempt to decrypt Caesar cipher using brute force (all possible shifts)
    
    Args:
        encrypted_text (str): The encrypted text to decrypt
    
    Returns:
        list: All possible decryptions with shift values
    """
    print(f"Brute force decryption for: {encrypted_text}")
    print()
    
    results = []
    for shift in range(26):
        decrypted = caesar_decrypt(encrypted_text, shift)
        results.append((shift, decrypted))
        print(f"Shift {shift:2d}: {decrypted}")
    
    return results


if __name__ == "__main__":
    # Run test cases
    test_caesar_cipher()
    
    print("=" * 50)
    print()
    
    # Demonstrate brute force decryption
    encrypted_message = "XLI WXIQC ERH XLI GSRHIVW"
    brute_force_decrypt(encrypted_message)
