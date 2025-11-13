from random import randint
from math import ceil

# Number of tries in Miller-Rabin test
T = 40

def possible_prime(n, h, m, a) :
    b = pow(a, m, n)

    if b != 1 and b != n-1 :
        for j in range(h-1) :
            if b!=n-1 and pow(b, 2, n) == 1 :
                return False
            elif b == n-1 :
                return True
            b = pow(b, 2, n)
        if b != n-1 :
            return False
    return True


def Miller_Rabin(n) :
    h = 0
    m = n-1
    # Get m and h s.t. n = 1 + (2**h)*m
    while m%2 == 0:
        m //= 2
        h += 1
    for i in range(T) :
        a = randint(2, n-2)   # Choose base a in Z/nZ*, randint includes both extremums
        if not possible_prime(n, h, m, a) :
            return False
    return True


def generate_prime(k) :
    if k <= 2 : # Causes errors in Miller-Rabin, and answer is trivial
        return 3
    while True :
        p = randint(2**(k-1), 2**k)
        if Miller_Rabin(p) :
            return p
        



def hex_to_int(h):
    return int(h, 16)

# Paramètres
a = 0xce29ff81fc92fb8d0609418e4c8d8038140672fb9f54fb0d73f185489fe5641f2cfc121f95f3104248550defb0f07ea69b52476f926546e8d93b0d7599d571292e3efd379eefa69ca9186c6b759b9a9615d39c9aed7863539dde172b31a887d50ff2fb53a27ff812fde12d1a1bca2df2d6f9b746614ab8a1e4299b5a2874449549f5ea49f908998b16f54fe3dd945115de7ba294156b9efa54885335f3c4ed9cd2d336e5d03dfa2385f7433b31aa77957934a21db5e873afe3a6cf940db3719c71161e56c461871f5cd971138db72ce64d1d998c2b729198570931d57a3bb591ec88f6b8a0927ae702fd2800278e0ce5fc5e16fe1a4579745deae01f241e13bf
q = 0xf410d3e1827b561e76c0c56771168d09e272bfe2c3b4535c0d52c4c05588bb8b
b = a + 2**1950


def find_p():
    k_min = (a - 1)//q + 1
    k_max = (b-1)//q

    if k_min%2 != 0 :
        k_min += 1
    
    while True:
        k = randint(k_min, k_max)
        p_candidate = 1 + k * q
        if p_candidate >= b:
            break
        if p_candidate >= a and Miller_Rabin(p_candidate):
            return p_candidate
    raise ValueError("Aucun premier trouvé dans l'intervalle")




def find_g(p):
    k = (p - 1) // q
    while True:
        h = randint(2, p-2)
        g = pow(h, k, p)
        if g != 1:
            return g


p = find_p()
g = find_g(p)
print("g =", g, "\np =", p)