ALPHABET_SIZE: int = 26

def shift_char(character: str, key: int) -> str:
    if not character.isalpha():
        return character

    alphabet_start: int = ord("A") if character.isupper() else ord("a")
    shifted: int = (ord(character) - alphabet_start + key) % ALPHABET_SIZE
    return chr(alphabet_start + shifted)

def encrypt(message: str, key: int) -> str:
    ciphertext: str = "" 
    for character in message:
       ciphertext += shift_char(character, key)
    return ciphertext

def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)


if __name__ == "__main__":
    message: str = input("Message: ")
    key: int = int(input("Key: "))

    ciphertext: str = encrypt(message, key) 
    print("Ciphertext:", ciphertext)

    plaintext: str = decrypt(ciphertext, key)
    print("Plaintext:", plaintext)

    assert plaintext == message

# print(decrypt("Ydaqz ynmd 42, qnnl 7.", 25))