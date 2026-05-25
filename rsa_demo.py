import sys

def generate_private_key():
    p, q = 61, 53
    n = p * q
    e = 17
    d = pow(e, -1, (p - 1) * (q - 1))
    return (n, e, d)

def derive_public_key(private_key):
    n, e, d = private_key
    return (n, e)

private_key = generate_private_key()
public_key = derive_public_key(private_key)

def encrypt(m, key):
    n, e = key
    return pow(m, e, n)

def decrypt(c, key):
    n, e, d = key
    return pow(c, d, n)

def sign(m, key):
    n, e, d = key
    return pow(m, d, n)

def verify(s, key):
    n, e = key
    return pow(s, e, n)

message = int(sys.argv[1])

print(f"message: {message}")
print()

print(f"encrypt(message, public_key)                     = {encrypt(message, public_key)}")
print(f"decrypt(encrypt(message), private_key)           = {decrypt(encrypt(message, public_key), private_key)}")
print(f"sign(message, private_key)                       = {sign(message, private_key)}")
print(f"verify(sign(message), public_key)                = {verify(sign(message, private_key), public_key)}")
print()

print(f"encrypt(encrypt(message), public_key)            = {encrypt(encrypt(message, public_key), public_key)}")
print(f"decrypt(message, private_key)                    = {decrypt(message, private_key)}")
print(f"sign(sign(message), private_key)                 = {sign(sign(message, private_key), private_key)}")
print(f"verify(message, public_key)                      = {verify(message, public_key)}")
