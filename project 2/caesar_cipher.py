# Basic Encryption and Decryption - Caesar Cipher
# Project 2 - Cyber Security Internship
# DecodeLabs Industrial Training Kit | Batch 2026

def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            # Keep uppercase and lowercase separately
            if char.isupper():
                shifted = (ord(char) - ord('A') + shift) % 26
                result += chr(shifted + ord('A'))
            else:
                shifted = (ord(char) - ord('a') + shift) % 26
                result += chr(shifted + ord('a'))
        else:
            # Spaces, numbers, symbols stay as they are
            result += char

    return result


def decrypt(text, shift):
    # Decryption is just encryption with reverse shift
    return encrypt(text, -shift)


def show_table(original, encrypted, decrypted):
    print("\n" + "=" * 55)
    print(f"  Original Text  : {original}")
    print(f"  Encrypted Text : {encrypted}")
    print(f"  Decrypted Text : {decrypted}")
    print("=" * 55)


def main():
    print("=" * 55)
    print("     BASIC ENCRYPTION & DECRYPTION - CAESAR CIPHER")
    print("     DecodeLabs Cyber Security | Project 2")
    print("=" * 55)

    while True:
        print("\nOptions:")
        print("  1. Encrypt a message")
        print("  2. Decrypt a message")
        print("  3. Show full demo (encrypt + decrypt)")
        print("  4. Quit")

        choice = input("\nEnter your choice (1/2/3/4): ").strip()

        if choice == '1':
            text = input("Enter text to encrypt: ")
            try:
                shift = int(input("Enter shift key (1-25): "))
                if shift < 1 or shift > 25:
                    print("Shift key must be between 1 and 25.")
                    continue
            except ValueError:
                print("Invalid shift key. Please enter a number.")
                continue

            encrypted = encrypt(text, shift)
            print(f"\nOriginal  : {text}")
            print(f"Encrypted : {encrypted}")
            print(f"Shift Key : {shift}")

        elif choice == '2':
            text = input("Enter text to decrypt: ")
            try:
                shift = int(input("Enter shift key used during encryption: "))
            except ValueError:
                print("Invalid shift key.")
                continue

            decrypted = decrypt(text, shift)
            print(f"\nEncrypted : {text}")
            print(f"Decrypted : {decrypted}")
            print(f"Shift Key : {shift}")

        elif choice == '3':
            text = input("Enter a message for demo: ")
            try:
                shift = int(input("Enter shift key (1-25): "))
            except ValueError:
                print("Invalid shift key.")
                continue

            encrypted = encrypt(text, shift)
            decrypted = decrypt(encrypted, shift)
            show_table(text, encrypted, decrypted)

        elif choice == '4':
            print("Exiting... Keep your data encrypted!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
