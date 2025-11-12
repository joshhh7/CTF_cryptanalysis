from math import ceil
import subprocess

# Import pkcs1.py from a ddifferent folder
import sys
import os
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
from pkcs1 import emsa_pkcs1_encode, os2ip, i2osp, rsa_pkcs_verify


m = "PPTI SERVER ACCESS ON 2025-10-24 09:20 UTC"
message_bytes = m.encode('utf-8')



# Construct the block with the structure we want
prefixe_bytes = emsa_pkcs1_encode(message_bytes, 62)
# Add maximum junk
octet_ff = b'\xff'
junk = octet_ff * 194
pad_junk_bytes = prefixe_bytes + junk

pad_junk = os2ip(pad_junk_bytes)
print("pad_junk  = ", hex(pad_junk))



# Compute cubic root using Newton's iteration
def newton_cubic_root_int(value) :
    # For our first estimation, we divide the bit length by 3
    L = value.bit_length()
    estimate = 1 << ceil(L/3)
    while(True) :
        new_estimate = estimate - (estimate**3 - value)//(3 * estimate**2)
        
        # Check convergence
        if new_estimate == estimate :
            # estimate might be slighty over the wanted value due to euclidian division
            while estimate**3 > value:
                estimate -= 1
            return estimate
        
        estimate = new_estimate

x = newton_cubic_root_int(pad_junk)
print("\nNewton iteration cubic root :\n", hex(x))



# Verification of signature
# Here we retrieved N and e from given public key, using OpenSSL command : 
#           openssl rsa -pubin -inform PEM -text -noout < pubkey.pem
N = 0x00ed6b8f06d5b030d247e97994dd1d04f3016981dbde88e5b8f799a30817ce8f7097c6e8a0ba5f7579eba746e77d1bd3627d01cab793d1185710a9c4d8822310471bb60126f95bfc0dac38ee26c4fb6742d39ac49f0e828e4cdaf42f491b10cc8edd8474af88e6ed31a5f7de20b784260a8a70af6e0206606491a32b2ba3d6cc5065c31835a90bb9f33779622c8400b4a46c4a247d6aebf02235861353cb9ced948027706633944362bf6f823730dc7d9f6e5c2b52a88359fcfd182dbd1d753009030a6488aa160d021c715e35065d542c0f6f62ef5fd1fd02d4f80ecef6af2abf695cbfdfae2fe769034ef2849c9a92d010970a3739c0f37efb71afdf16abda4d
e = 3

if rsa_pkcs_verify(N, e, message_bytes, i2osp(x, 256)) :
    print("\nVerification successfull :)")
else :
    print("Failed Verification :(")

print("x < N ? ", x<N)
print("x**3 < N ? ", x**3<N)
print("pad_junk < N ? ", pad_junk<N)
print("x**e == x**e%N ? ", x**e == x**e%N)
print("bit length of x : ", x.bit_length())


# Set the right length (256 bytes)
hexa_length = len(hex(x))-2
resultat_final = "0x" + "0"*(512-hexa_length) + hex(x)[2:]
print("\nFinal result (256 bytes) : ", resultat_final)