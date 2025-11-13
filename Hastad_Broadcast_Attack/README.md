# Håstad Broadcast Attack 📢

## Context
A message $m$ was broadcasted, meaning a person sent the same encrypted message to different people, using each's RSA public key. Moreover,  the public exponent of all receivers is small, ($e = 3$ here). Our goal as an attacker is to recover the message $m$. This attack is called the [Håstad broadcast attack](https://docs.xanhacks.xyz/crypto/rsa/08-hastad-broadcast-attack/). In the CTF context, we are given three ciphertexts $c_i$ encrypted by three public keys $(e, n_i)$ for $i={1,2,3}$. We also know from RSA keys construction that each $n_i$ are coprime.

## Chinese Remainder Theorem
We have the following system of equations (where $m^3$ is unknown) :

$$
\begin{align*}
m^3 &\equiv c_1 \pmod{n_1} \\
m^3 &\equiv c_2 \pmod{n_2} \\
m^3 &\equiv c_3 \pmod{n_3}
\end{align*}
$$

We know from the [Chinese Remainder Theorem (CRT)](https://brilliant.org/wiki/chinese-remainder-theorem/) that there exists a unique solution $x$ to the equation :

$$
m^3 \equiv x \pmod N
$$

where $N=n_1 \times n_2 \times n_3$.  
This $x$ can be computed using this formula :

$$
x = \sum_{i=1}^n c_i \times y_i \times z_i \pmod N
$$

where $y_i = \frac{N}{n_i}$ &thinsp; and &thinsp; $z_i = y_i^{-1} \pmod{n_i}$ computed using Euclide's extended algorithm.  

In RSA encryptions, the message $m$ we want to encrypt is always smaller than the public key's modulus. We have $m < n_i$ for all $i$ which implies $m^3 < n_1 \cdot n_2 \cdot n_3$. Therefore since $m^3 < N$, finding $x$ as previously described is usefull because we have **$m^3 = x$**. Computing $m$ from $m^3$ will only require to compute cubic root on 'normal' integers, not modulo $N$.

## Newton's iteration for cubic roots
Computing the cubic root of such large integers is not possible via native python functions. We must use an appropriate algorithm called [Newton's method](https://en.wikipedia.org/wiki/Newton%27s_method). This method allows us to iteratively compute the root of a function $f(x)$ from an initial guess $x_0$. Here the function we have is $f(x) = x^3 - m^3$. For our initial guess, we can divide the bit length of $m^3$ by 3, and fix $x_0$ as 2 to the power of that result. This initial guess is greater than the true root, and we iterate until convergence the following formula : 

$$
x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}
$$

Newton's iteration works on real values. But since we are working on integers, we'll use euclidean divisions.

