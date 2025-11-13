# Find Generator of Specified Order 🔄

## Problem
Given integers $a$, $b$ and $q$, find $(p,g)$ such that $p$ is prime and $a \le p \le b$,  and $g$ is a generator of order $q$ modulo $p$.

## Approach

### Finding $p$

For $p$ to be of order $q$, we must have $q \mid p-1$.  
We can then construct $p$ by choosing $k$ an even number of right size, such that :

$$
p = 1+qk
$$

$k$ has to be even since $q$ and $p$ are odd (large primes). So $qk= p-1$ is even.  

### Finding $g$

To find $g$, we do the following steps :  
1. Choose $x$ uniformely at random in $\{2, ...,p-2\}$
2. Compute $g = x^{(p-1)//q} \mod p$
3. If $g=1$, start over
4. Else, we have :

$$
\begin{align*}
g^q &\equiv x^{(p-1)} \mod p\\
&\equiv 1 \mod p
\end{align*}
$$

from [Fermat's little theorem](https://en.wikipedia.org/wiki/.Fermat%27s_little_theorem). So $g$ is of order $q$ modulo $p$.

