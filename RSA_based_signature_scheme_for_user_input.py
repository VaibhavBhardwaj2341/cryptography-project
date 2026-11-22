import math
import hashlib

# Find GCD
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# Modular inverse
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

# ---------------- RSA KEY GENERATION ----------------

# Small primes used for demonstration
p = 61
q = 53

n = p * q
phi = (p - 1) * (q - 1)

# Choose public exponent
e = 17

if gcd(e, phi) != 1:
    print("Invalid value of e")
    exit()

# Calculate private exponent
d = mod_inverse(e, phi)

print("Public Key :", (e, n))
print("Private Key:", (d, n))

# ---------------- USER INPUT ----------------

message = input("\nEnter message: ")

# Create SHA-256 hash of message
hash_value = hashlib.sha256(message.encode()).hexdigest()

# Convert hash to integer
hash_int = int(hash_value, 16) % n

print("\nMessage Hash:", hash_value)

# ---------------- SIGNATURE GENERATION ----------------

# Signature = Hash^d mod n
signature = pow(hash_int, d, n)

print("Digital Signature:", signature)

# ---------------- SIGNATURE VERIFICATION ----------------

# Recover hash using public key
verified_hash = pow(signature, e, n)

print("Recovered Hash:", verified_hash)
print("Original Hash :", hash_int)

if verified_hash == hash_int:
    print("\nSignature Verified Successfully!")
else:
    print("\nSignature Verification Failed!")