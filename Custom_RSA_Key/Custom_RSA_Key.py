import base64
from Crypto.Util.number import getPrime
from math import gcd
from Crypto.PublicKey import RSA


# We add a suffix BBBB because we're not allowed to have the string at the end of the key
e_base64 = b'+++CUSTOM+++BBBB'      # We choose BBBB because it is odd
print("e_base64 =", e_base64)
e_bytes = base64.b64decode(e_base64)
e = int.from_bytes(e_bytes, byteorder='big')
print("e = ", e)

assert e%2 != 0, "Exponent e is not odd !!!"



length = 1024   # Minimum length for security level of 2048 bits on N
public_key = b''



# We search for p and q such that e and (q-1)(p-1) are coprime
while e_base64 not in public_key :
    p = getPrime(length)
    q = getPrime(length)
    phi = (p-1)*(q-1)
    if (gcd(phi, e) == 1) :
        print("\nPrimes q and p were sucessfully found...")
        # Construct the keys
        N = p*q
        d = pow(e, -1, phi)
        private_key = RSA.construct((N, e, d, p, q))
        public_key = private_key.publickey().export_key(format='PEM')
        if e_base64 not in public_key :
            print("Unfortunately position of e is not a multiple of 3 :(  Researching for p and q")

print("Key pair is successfully generated :)")


print("\n Generated public key :")
print(public_key.decode())