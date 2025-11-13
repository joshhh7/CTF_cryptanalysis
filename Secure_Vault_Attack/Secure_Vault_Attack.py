from Crypto.Util.number import inverse, long_to_bytes
from hashlib import sha256
import subprocess
# Import pkcs1.py from a different folder
import sys
import os
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
from pkcs1 import os2ip




def key_expansion(seed : bytes) -> bytes:
    """
    Returns 256 bits of pseudo-random from the seed
    """
    state = seed
    output = b''
    for i in range(8):
        state = sha256(state).digest()
        output += state[:4]
    return output



def find_key(IV_connu) :
    for i in range(0, 2**16) :
        seed = i.to_bytes(2, 'big')
        key_material = key_expansion(seed)
        K = key_material[0:16]
        IV = key_material[16:32]
        IV_test = os2ip(IV)
        if IV_test == IV_connu :
            return os2ip(K)



# The IV (initialization vector) is found along side the encrypted ciphertext
IV_known = 0xcb695b08f9f4b52b0d7b6f21cb356133
key = find_key(IV_known)
print("Recovered secret key :", hex(key))



command = ["openssl", "enc", "-d", "-aes-128-cbc", "-K", str(hex(key))[2:], "-iv", str(hex(IV_known))[2:], "-base64", "-in", "sensitive_data.txt"]

print("\nDecrypted sensitive data :")
subprocess.run(command, capture_output=False, text=True, check=False)
