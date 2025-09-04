def caesar_cipher(text, shift, mode='encrypt'):
    result = ''
    
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            # Shift character and wrap around alphabet
            shifted = (ord(char) - base + shift) % 26 + base
            result += chr(shifted)
        else:
            # Leave non-alphabet characters unchanged
            result += char

    return result


def main():
    print("=== Caesar Cipher ===")
    
    while True:
        choice = input("Do you want to (E)ncrypt or (D)ecrypt? (or Q to quit): ").lower()
        
        if choice == 'q':
            print("Goodbye!")
            break
        elif choice not in ('e', 'd'):
            print("Invalid choice. Please enter E, D, or Q.")
            continue

        message = input("Enter your message: ")
        try:
            shift = int(input("Enter shift value (integer): "))
        except ValueError:
            print("Shift value must be an integer.")
            continue

        mode = 'encrypt' if choice == 'e' else 'decrypt'
        output = caesar_cipher(message, shift, mode)

        print(f"\nResult ({mode}ed): {output}\n")


if __name__ == "__main__":
    main()