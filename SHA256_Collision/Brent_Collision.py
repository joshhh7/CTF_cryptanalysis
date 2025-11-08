from hashlib import sha256
import time

# Import pkcs1.py from a different folder
import sys
import os
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
from pkcs1 import os2ip




start = time.time()

operateur = "Erin"
operateur_bytes = operateur.encode('utf-8')
x0 = b''

# Define the function
def f(x) :
    h = sha256(operateur_bytes + x)
    h_bytes =  h.digest()
    return h_bytes[:7]


power = 1
lambda_ = 1
tortoise = x0
hare = f(x0)

# We begin the search of collision and keep track of the number of iterations
j=0
while tortoise != hare:
    if power == lambda_:
            tortoise = hare
            power *= 2
            lambda_ = 0
    hare = f(hare)
    lambda_ += 1
    j+=1
    if j > 2**32 :
         j=-1
         print("STOP too many iteration")
         break


if j!=-1 :
    print("nombre d'itération :", j)
    # Find the position of the first repetition of length λ
    tortoise = hare = x0
    for i in range(lambda_) :
         hare = f(hare)
    # The distance between the hare and tortoise is now λ.
    
    # Next, the hare and tortoise move at same speed until they agree
    mu = 0
    while True:
        next_t = f(tortoise)
        next_h = f(hare)
        if next_t == next_h :
             break
        tortoise = next_t
        hare = next_h
        mu += 1
    
    
    res1 = os2ip(operateur_bytes + tortoise)
    res2 = os2ip(operateur_bytes + hare)
    print("tortoise = ", hex(res1))
    print("hare = ", hex(res2))
    
    end = time.time()
    time_taken = end - start
    minutes = int(time_taken // 60)
    seconds = time_taken % 60
    print("Time taken to find collision : ", minutes, "min ", seconds, "s")