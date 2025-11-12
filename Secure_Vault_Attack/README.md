# Secure Vault attack 🔒

## Secure vaults
A secure vault is a material component in a computer that allows one to store sensitive data in a dedicated memory space, where the processor has no direct access. As a result, even with a compromised operating system, the encrypted sensitive data cannot be accessed by an attacker.  

## Encryption
In this CTF, the sensitive data located in the secure vault is symmetrically encrypted.  
The secret key and initialization vector (IV) are obtained as follows :  
First, biometric data are extracted from the user when initializing the secure vault. This data is used to construct a seed, which produces a pseudo-random string of 256 bits. This process is done by the function $\texttt{key\_expansion()}$, which was given by the game.  
Then, a key $\texttt{k}$ of 128 bits and an IV of 128 bits are derived :
```python
key_material = key_expansion(seed)
K = key_material[0:16]
IV = key_material[16:32]
```

## Implementation vulnerability
The game's encryption algorithm has a huge vulnerabilty. The seed extracted from the biometric data is only 16 bits long. The seed is short enough for us to recover the secret key with a simple brut force attack.