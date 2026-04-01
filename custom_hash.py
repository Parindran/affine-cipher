# Custom polynomial rolling hash

def custom_hash(text):
    p = 31
    m = 10**9 + 9

    hash_value = 0
    power = 1

    for char in text:
        hash_value = (hash_value + (ord(char) - 96) * power) % m
        power = (power * p) % m

    return hash_value


if __name__ == "__main__":
    print(custom_hash("HELLO"))