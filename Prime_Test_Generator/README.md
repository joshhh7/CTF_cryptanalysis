# Primality Test and Prime Number Generator 🪄

## Goal
We want to implement a function that verifies if a number $n$ is prime or composite. We use a probabilistic approach using the [Miller-Rabin primality test](https://en.wikipedia.org/wiki/Miller%E2%80%93Rabin_primality_test).

## Mathematical background
This primality test is based on [Euler's criterion](https://en.wikipedia.org/wiki/Euler%27s_criterion) :  
Let $p$ be an odd prime number. For all $a$ coprime with $p$, we have :

$$
    a^{(p-1)/2} \mod p \in \{1, p-1\}
$$

In particular, with [Fermat's little theorem](https://en.wikipedia.org/wiki/Fermat%27s_little_theorem) we have for $p$ a prime number and $a$ an integer non divisible by $p$ :  

$$
a^{p-1} \equiv 1 \mod p
$$

We can iteratively use Euler's criterion's contraposition to prove that an integer $n$ is composed. However, we cannot determine that it is prime if $n$ passes that test. There exist composite numbers called [strong pseudoprimes](https://en.wikipedia.org/wiki/Strong_pseudoprime) that pass that iterative test for a base $a$.

However from the [Rabin-Monier theorem](https://www.ams.org/journals/mcom/1997-66-218/S0025-5718-97-00836-3/S0025-5718-97-00836-3.pdf) we know that :  
If $n$ is a composite odd integer, the probaility of an element $a$ chosen uniformely at random in $\{1, ..., n-1\}$ such that $n$ is a strong pseudoprime in base $a$ is bounded by $\frac{1}{4}$.  

We can then build a probabilistic Monte-Carlo type algorithm to test primality of $n$, by testing repeatedly if it is composite for a base $a$ chosen uniformely at random in $(\mathbb{Z}/n\mathbb{Z})^*$. If we repeat the composite test $T$ times, the probability of error is $\frac{1}{4^T}$. Picking $T=40$ in our implementation is largely sufficient here.

### Prime number generator
Using Miller-Rabin's primality test, we can build a probabilistic algorithm of Las Vegas type (or a mixed "Atlantic City" type, since Miller-Rabin has an error probability) that generates a prime number :  
1. Choose $n$ uniformely at random in a wanted interval

2. If *Miller_Rabin(n) == True* return $n$, else go back to 1.

