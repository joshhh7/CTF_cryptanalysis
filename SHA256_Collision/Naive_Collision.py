from hashlib import sha256
from random import randint
import time
# Import pkcs1.py from a different folder
import sys
import os
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
from pkcs1 import os2ip, i2osp



start = time.time()

dictionary = {}
max_input = 2**56-1
operateur = "Erin"
operateur_bytes = operateur.encode('utf-8')

# According to birthday paradox, 2**32 tries should be enough
tries = 0
while tries < 2**32 :
    # Generate hash input
    x = randint(0, max_input)
    sha_input = operateur_bytes + i2osp(x, 7)

    # Compute the hash
    h_256 = sha256(sha_input)
    h_bytes =  h_256.digest()
    h = h_bytes[:7]

    # Check collision
    if (h in dictionary) and (dictionary[h] != sha_input) :
        x1 = os2ip(dictionary[h])
        x2 = os2ip(sha_input)
        print("Collision found !!!\nx1 = ", hex(x1), "\nx2 = ", hex(x2))
        break
    else :
        # If no collision, add pair to dictionary
        dictionary[h] = sha_input
    tries += 1

print("Number of tries :", tries)


end = time.time()
time_taken = end - start
minutes = int(time_taken // 60)
seconds = time_taken % 60
print("Time taken to find collision : ", minutes, "min ", seconds, "s")