# Shared modulus Attack 👥

## Context
Two users share a common RSA public key modulus $N$. A message $m$ was sent to these 2 users using their respective public key $(e_1, N)$ and $(e_2, N)$. An eavesdroppper, who only has knowledge of the public keys, wants to retrieve the original message $m$.

## Attack logic
### Special case
There is a special case where the attack can be done differently than the general case. The condition here is that $e_1$ and $e_2$ are coprime ($\texttt{gcd}(e_1, e_2) = 1$). We can recover $m$ as followed :
1. Compute the [Bézout coefficient](https://en.wikipedia.org/wiki/B%C3%A9zout%27s_identity) $u$ and $v$ such that $ue_1 + ve_2 = 1$
2. We have :

$$
c_1 = m^{e_1} \pmod N \;\text{ and }\; c_2 = m^{e_2}\!\mod N
$$

We can then compute

$$
c_1^{u} \cdot c_2^{v} = m^{ue_1} \cdot m^{ve_2} = m^{ue_1 + ve_2} = m\!\mod N
$$


### General case
In the genral case where $\texttt{gcd}(e_1, e_2) \neq 1$, we use a similar but lightly different approach.
1. Compute $t_1 \equiv e_1^{-1} \!\mod{e_2} \;\text{ and }\; t_2 = (t_1e_1 -1)/e_2$  
We have $t_1e_1 \equiv 1\!\mod{e_2}$, &thinsp;  
so&thinsp; $t_1e_1 = t_2e_2 + 1$ &thinsp;  
and $e_2 \mid (t_1e_1 -1)$
2. We can compute

$$
\begin{align*}
c_1^{t_1}c_2^{-t_2} &\equiv m^{e_1t_1}m^{-e_2t_2}\!\mod N\\
&\equiv m^{1+e_2t_2}m^{-e_2t_2}\!\mod N \\
&\equiv m^{1+e_2t_2 - e_2t_2}\!\mod N \\
&\equiv m\!\mod N
\end{align*}
$$
