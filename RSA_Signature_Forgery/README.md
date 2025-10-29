# RSA signature forgery ✒️

## Context
Here we consider the RSA signature scheme with PKCS#1 v1.5 padding, described as followed :  
> Public key (N,e) - Private key d  
> $\text{Signature} = \text{Bloc}^{d} \pmod N $
> , with **Bloc** having the following structure :  
>```
>+------+----------------------------------------------------+----+---------+---+  
>| 0001 | FFFFFFFFFFF............................FFFFFFFFFFF | 00 | HASH_ID | H |
>+------+----------------------------------------------------+----+---------+---+
>```
> Where H is the SHA-256 hash of the message.  

However, the game's signature verification code has a major implementation bug, coupled with the fact that encryption exponent $e = 3$.  
The implementation bug is described as followed :
