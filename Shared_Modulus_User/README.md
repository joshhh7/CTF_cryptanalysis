# Shared modulus factorization 🧑‍🤝‍🧑

## Context
A group of individuals share the same modulus $N = pq$ on their RSA public key, with different public and private exponents $(e_i, d_i)$. A malicious user, called user 1 here, wants to retrieve private key $d_2$ from user 2. What user 1 has at his disposal :
- $d_1$ his personal private key
- $N$ the shared modulus
- $e_1$ his personal public exponent
- $e_2$ user 2's personal public exponent

## Attack
1. User 1 can compute $p$ and $q$, using a [factorization algorithm](https://di-mgt.com.au/rsa_factorize_n.html) derived from [Miller-Rabin's primality test](https://en.wikipedia.org/wiki/Miller%E2%80%93Rabin_primality_test).  
2. User 1 can compute $\phi(N) = (p-1)(q-1)$
3. User 1 can compute $d_2 = e_2^{-1} \mod{\phi(N)}$  

As a result, in a shared modulus context, every user is able to retrieve any private key $d_i$, which is a huge security vulnerability.

## Factorizing N
The first step is to compute $p$ and $q$, knowing $d_1$, $e_1$ and $N$. We have the following :

$$
\begin{align*}
ed &\equiv 1 \mod{\phi(N)} \\
ed-1 &\equiv 0 \mod{(p − 1)(q − 1)} \\
ed-1  &= s(p − 1)(q − 1)
\end{align*}
$$

From [Euler's theorem](https://en.wikipedia.org/wiki/Euler%27s_theorem), we have for any $g \neq 0$ :

$$
\begin{align*}
g^{ed-1} &\equiv g^{(p-1)(q-1)^s} \mod N\\
g^{ed-1} &\equiv 1^s \mod N\\
g^{ed-1} &\equiv 1 \mod N
\end{align*}
$$

next we want to compute $x$ such as :

$$
x = \sqrt{g^{ed-1}} g^{\frac{ed-1}{2}}
$$

We then have :

$$
\begin{align*}
x^2 -1 &\equiv 0 \mod N\\
(x-1)(x+1) &\equiv 0 \mod N
\end{align*}
$$

If $x \neq \pm1 \mod N$, we have :

$$
\begin{align*}
&N \mid (x-1)(x+1)\\
&pq \mid (x-1)(x+1)\\
p\mid (x-1)(x+1) &\text{ and } q\mid (x-1)(x+1)
\end{align*}
$$

From [Euclide's lemma](https://en.wikipedia.org/wiki/Euclid%27s_lemma), we have $p\mid(x-1)$ or $p\mid(x+1)$, same with $q$.  

To recover a factor of $N$, we can compute $y = \texttt{gcd}(x-1, N)$.  

If $x = 1 \mod N$, we take the square root $x_2 = \sqrt x = g^{\frac{ed-1}{4}}$.  
Since :

$$
\begin{align*}
x_2^2 = x &\equiv 1 \mod N\\
x_2^2 - 1 &\equiv 0 \mod N
\end{align*}
$$

We can compute $y_2 = \texttt{gcd}(x_2-1, N)$ and see if it gives a factor of $N$.  
If not, we can repeat this process until :
- We have successfully factored $N$

- Or $2 \nmid\frac{ed-1}{2^s}$, then choose another $g$
