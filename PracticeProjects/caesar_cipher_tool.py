# Encrypt, decrypt, and brute-force text using the Caesar cipher.
# Practice: strings, modular arithmetic, ord/chr, and CLI menus.


def shift_text(text, shift):
    result = []
    shift %= 26
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(ch)
    return "".join(result)


def brute_force(ciphertext):
    return [(shift, shift_text(ciphertext, -shift)) for shift in range(1, 26)]


def read_shift():
    value = int(input("Shift (integer): ").strip())
    return value


def main():
    print("Caesar Cipher Tool - preserves case and non-letter characters.")
    while True:
        print("\n1. Encrypt\n2. Decrypt\n3. Brute-force all shifts\n4. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                text = input("Plaintext: ")
                print("Ciphertext:", shift_text(text, read_shift()))
            elif choice == "2":
                text = input("Ciphertext: ")
                print("Plaintext:", shift_text(text, -read_shift()))
            elif choice == "3":
                text = input("Ciphertext: ")
                for shift, candidate in brute_force(text):
                    print(f"Shift {shift:2d}: {candidate}")
            elif choice == "4":
                break
            else:
                print("Choose an option from 1 to 4.")
        except ValueError:
            print("Shift must be a valid integer.")


if __name__ == "__main__":
    main()
