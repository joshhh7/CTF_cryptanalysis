from random import randint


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
    for i in range(40) :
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