def caesar_encrypt(message, shift):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""

    for char in message.upper():
        if char in alphabet:
            index = alphabet.index(char)
            new_index = (index + shift) % 26
            result += alphabet[new_index]
        else:
            result += char

    return result


def substitute(message, cipher_alphabet):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""

    for char in message.upper():
        if char in alphabet:
            index = alphabet.index(char)
            result += cipher_alphabet[index]
        else:
            result += char

    return result


def inverse_substitute(message, cipher_alphabet):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""

    for char in message.upper():
        if char in cipher_alphabet:
            index = cipher_alphabet.index(char)
            result += alphabet[index]
        else:
            result += char

    return result


def vigenere_encrypt(message, key):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    key = key.upper()
    key_index = 0

    if not key or not all(char in alphabet for char in key):
        raise ValueError("Invalid key")

    for char in message.upper():
        if char in alphabet:
            index = alphabet.index(char)
            shift = alphabet.index(key[key_index % len(key)])
            new_index = (index + shift) % 26
            result += alphabet[new_index]
            key_index += 1
        else:
            result += char

    return result


def vigenere_decrypt(message, key):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    key = key.upper()
    key_index = 0

    if not key or not all(char in alphabet for char in key):
        raise ValueError("Invalid key")

    for char in message.upper():
        if char in alphabet:
            index = alphabet.index(char)
            shift = alphabet.index(key[key_index % len(key)])
            new_index = (index - shift) % 26
            result += alphabet[new_index]
            key_index += 1
        else:
            result += char

    return result

if __name__ == "__main__":
    # A1 Caesar Cipher
    print(caesar_encrypt("HELLO", 3))
    print(caesar_encrypt("HELLO", 26))
    print(caesar_encrypt("XYZ", 3))
    print(caesar_encrypt("Hello World!", 3))

    # A2 Substitution Cipher
    cipher_alphabet = "QWERTYUIOPASDFGHJKLZXCVBNM"

    print(substitute("HELLO", cipher_alphabet))
    print(inverse_substitute("ITSSG", cipher_alphabet))

    # A3 Vigenere Cipher
    print(vigenere_encrypt("HELLO", "KEY"))
    print(vigenere_decrypt("RIJVS", "KEY"))
    print(vigenere_encrypt("HE LLO", "KEY"))