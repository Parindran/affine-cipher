from affine_cipher import encrypt, decrypt
from custom_hash import custom_hash

text = "HELLO"
a = 5
b = 8

cipher = encrypt(text, a, b)

hash_value = custom_hash(cipher)

decrypted = decrypt(cipher, a, b)

print("Plain:", text)
print("Cipher:", cipher)
print("Hash:", hash_value)
print("Decrypted:", decrypted)