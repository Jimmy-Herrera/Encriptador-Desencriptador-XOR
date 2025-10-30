import random
def xor_cipher(texto):
    llave = ''.join(str(random.randint(0, 1)) for _ in texto)
    cifrado = ''.join(
        chr((ord(c) + 1) % 256) if k == '1' else chr((ord(c) - 1) % 256)
        for c, k in zip(texto, llave)
    )
    print("Key:           ", llave)
    print("Encrypted text:   ", cifrado)
    print("Decoded text:  ", texto)
if __name__ == "__main__":
    mensaje = input("Enter the text to encrypt: ")
    xor_cipher(mensaje)