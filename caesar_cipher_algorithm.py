def caesar_cipher_encrypt(text, shift):
    encrypted_text = ""
    for char in text:
        if char.isalpha():  # check if the character is a letter
            shifted = ord(char) + shift
            if char.islower():
                if shifted > ord('z'):
                    shifted -= 26
                elif shifted < ord('a'):
                    shifted += 26
            elif char.isupper():
                if shifted > ord('Z'):
                    shifted -= 26
                elif shifted < ord('A'):
                    shifted += 26
            encrypted_text += chr(shifted)
        else:
            encrypted_text += char  # if not a letter, append the character unchanged
    return encrypted_text

def main():
    while True:
        print("Choose operation:")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")
        choice = input("Enter your choice (1, 2, or 3): ")

        if choice == '1':
            plaintext = input("Enter the message to encrypt: ")
            shift = int(input("Enter the shift value (a positive integer): "))
            encrypted_message = caesar_cipher_encrypt(plaintext, shift)
            print("Encrypted message:", encrypted_message)
        elif choice == '2':
            ciphertext = input("Enter the message to decrypt: ")
            shift = int(input("Enter the shift value (a positive integer): "))
            decrypted_message = caesar_cipher_decrypt(ciphertext, shift)
            print("Decrypted message:", decrypted_message)
        elif choice == '3':
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def caesar_cipher_decrypt(text, shift):
    decrypted_text = ""
    for char in text:
        if char.isalpha():
            shifted = ord(char) - shift
            if char.islower():
                if shifted > ord('z'):
                    shifted -= 26
                elif shifted < ord('a'):
                    shifted += 26
            elif char.isupper():
                if shifted > ord('Z'):
                    shifted -= 26
                elif shifted < ord('A'):
                    shifted += 26
            decrypted_text += chr(shifted)
        else:
            decrypted_text += char
    return decrypted_text


if __name__ == "__main__":
    main()
