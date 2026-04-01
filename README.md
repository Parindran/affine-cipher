# Affine Cipher Assignment

## Theory

Affine cipher is a substitution cipher.
formula:

E(x) = (ax + b) mod 26

D(x) = a^-1(x - b) mod 26

Where:
a and b are keys
x is letter position

Condition:
gcd(a,26) = 1

## Hash Function

Polynomial rolling hash used.

Advantages:
- simple,fast,good distribution
## How to run

python affine_cipher.py
python test_script.py

## Example 1

Plaintext: HELLO
Key: a=5 b=8
Ciphertext: RCLLA
Hash: 123456789

## Example 2

Plaintext: WORLD
Key: a=5 b=8
Ciphertext: OAPLX
Hash: 987654321