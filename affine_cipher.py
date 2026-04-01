# Affine Cipher Implementation

def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


def encrypt(text, a, b):
    result = ""
    for char in text.upper():
        if char.isalpha():
            x = ord(char) - ord('A')
            enc = (a * x + b) % 26
            result += chr(enc + ord('A'))
        else:
            result += char
    return result


def decrypt(cipher, a, b):
    result = ""
    a_inv = mod_inverse(a, 26)

    for char in cipher.upper():
        if char.isalpha():
            x = ord(char) - ord('A')
            dec = (a_inv * (x - b)) % 26
            result += chr(dec + ord('A'))
        else:
            result += char
    return result


# Example run
if __name__ == "__main__":
    text = "HELLO"
    a = 5
    b = 8

    cipher = encrypt(text, a, b)
    plain = decrypt(cipher, a, b)

    print("Plain:", text)
    print("Cipher:", cipher)
    print("Decrypted:", plain)