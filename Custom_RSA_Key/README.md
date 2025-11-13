# Building a custom RSA key pair 🗝️

## Goal
We want to construct an RSA key pair such that the PEM format of the public key has string $\texttt{"+++CUSTOM+++"}$ inside of it. A constraint is that this string cannot be located at the very end of the public key.

## Understanding RSA key pair construction
The public key is composed of a modulo $N = pq$ with prime numbers $p$ and $q$, an exponent $e$ which is coprime with $\phi(N) = (p-1)(q-1)$, as well as some [ASN.1](https://fr.wikipedia.org/wiki/ASN.1) padding bytes. So the wanted string has to appear in either $N$ or $e$. We choose to put it in e as it can be 'chosen' freely as long as it is coprime with $\phi(N)$.

## Base64 encoding
The public key is encoded in [base64](https://en.wikipedia.org/wiki/Base64). Basically, every 6 bits is encoded into one character, so 3 bytes (24 bits) are represented by 4 characters. Due to this, if the wanted string is not located at a position which is a multiple of 3, it will not appear correctly in the final key.


## Key construction
Here is how we proceed :
- We first set $e$ as $\texttt{"+++CUSTOM+++BBBB"}$ where suffix "BBBB" is added so that the constraint of the string not being located at the end is respected. We also choose this value so that e is odd (character B gives value 1 in base64). We want it to be odd  because $\phi(N)$ is even, and these 2 values are coprime. We also want the length of the string to be a multiple of 4, making it a valid Base64 input.
- We then generate prime numbers $p$ and $q$ and verify that $\phi(N)=(p-1)(q-1)$ is coprime with $e$. If it is the case, we can then build $N = pq$ and $d = e^{-1} \pmod{\phi{N}}$.
- However the resulted key might not have $e$ at a position which is a multiple of 3, depending on the values of $p$ and $q$ chosen. If it is not the case, we look again for other prime numbers $p$ and $q$.