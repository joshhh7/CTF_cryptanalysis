# RSA signature forgery ✒️

## Context
Here we consider the RSA signature scheme with PKCS#1 v1.5 padding, described as followed :  
> Public key (N,e) - Private key d  
> $\texttt{Signature} = \text{Bloc}^{d} \pmod N $
> , with $\texttt{Bloc}$ having the following structure (hexadecimal) :  
>```
>+------+----------------------------------------------------+----+---------+---+  
>| 0001 | FFFFFFFFFFF............................FFFFFFFFFFF | 00 | HASH_ID | H |
>+------+----------------------------------------------------+----+---------+---+
>```
> Where $\texttt{H}$ is the SHA-256 hash of the message.  

However, the game's signature verification code has a major implementation bug, coupled with the fact that encryption exponent $e = 3$.  
The implementation bug leads to a signature being valid if $\texttt{Bloc}=\texttt{Signature}^{e}\pmod N$ has the following structure :
```
+------+------------------+----+---------+---+---------------------------------+  
| 0001 | FFFFFFFFFFFFFFFF | 00 | HASH_ID | H | JUUUUUUUUUUUUUUUNNNNNNNNNNNNNNK |  
+------+------------------+----+---------+---+---------------------------------+
```
where :  
- `<junk>` is of length 194 bytes and is ignored during verification process (thus can be chosen arbitrarily).
- forced prefix is of length 62 bytes

## Forgery tactics
In order to produce a valid signature for a given challenge $\texttt{m}$, we need to find $\texttt{X}$ such that $\texttt{X}^{3}\pmod N$ has the structure described previously, which is infeasible as this is the RSA problem.  
However it is possible to compute $\text{X}$ if it is small enough such that $\text{X}^{3} < N$. As $\text{X}^{3}$ is not affected when put modulo N, computing its cubic root is done on "normal" integers.  
Since we only take the integer part of the cubic root, when we raise again to the power of 3, the result will be smaller than the initial value. We must hope that the result has a value bigger than :
```
+------+--------------------+---------+---+----------------------------------+
| 0001 | FFFFFFFFFFFFFFFF00 | HASH_ID | H | 00000000000..........00000000000 |
+------+--------------------+---------+---+----------------------------------+
```
With the lengths we choose and manipulate here, by choosing `<junk>` to be its maximum value possible ($\text{0xFFFFFF...FFF}$), the result will always fall in the right interval.

## Use of SageMath
Computing cubic roots of such big numbers is not possible with native python functions. It requires a specific algorithm known as the Newton–Raphson method. [SageMath](https://www.sagemath.org/)'s native functions use better suited algorithms for such sizes of numbers.
