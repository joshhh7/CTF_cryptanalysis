# SHA-256 Prefix Collision  💥

## I &thinsp; Context
We are trying to find a collision on the first 56 bits of the SHA-256 hash of two different inputs with an identical prefix.  
In other words, for a fixed $\text{prefix}$ we're searching for $x_1$ and $x_2$ such that :  

&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; $\texttt{Sha256}(\text{prefix || } x_1)\texttt{[:7]} = \texttt{Sha256}(\text{prefix || } x_2)\texttt{[:7]}$

with &thinsp; $\texttt{Sha256}: \texttt{bytes}\rightarrow \texttt{bytes}$, &thinsp; so we take the $7 \times8 = 56$ first bits of its outputs.



## II &thinsp; Birthday Attack

### II.1 &thinsp; Birthday paradox
The [birthday paradox](https://betterexplained.com/articles/understanding-the-birthday-paradox/) shows that the probability that two people in the same room share the same birthday is counterintuively high. For only 23 poeple, the probabilty exceeds 50%.  
We can apply this paradox to the context of a collision search. More generally, for an output space $N$ ($N = 365$  in the birthday context), around $\sqrt{N}$ tries are needed to get a collision with probability over 50%.  
In our case, we can find a collision in about $\sqrt{N}=\sqrt{2^{56}}=(2^{56})^\frac{1}{2} = 2^{28}$ evaluations of the hash function.

### II.2 &thinsp; Naïve strategy
 1. &thinsp; Initialize empty dictionary $D$
 2. &thinsp; Generate hash input $x$ in the correct format
 3. &thinsp; Compute $h = \texttt{Sha256(x)}\texttt{[:7]}$
 4. &thinsp; If&thinsp; $h$ is already a key in $D$ &thinsp;and&thinsp; $D[h] \neq x$, &thinsp; return $(D[h], x)$  
&thinsp; Else insert $D[h] = x$, &thinsp; go back to step 2  

The issue with this method is the huge amount of memory needed (at least 8Go) to store such a dictionary.  
I managed to find a collision using an implementation of this method in $2^{25} <$ 40 428 295 $< 2^{26}$ tries. However this successfull outcome is most likely due to luck in the random hash input generations. Most of the implementation's executions terminated prematurely without finding any collision, likely due to memory limitations.


### II.3 &thinsp; Brent's cycle detection
To overcome this memory bottleneck, we use an algorithm called [Brent's cycle detection](https://www.geeksforgeeks.org/dsa/brents-cycle-detection-algorithm/). This algorithm does not require any memory and finishes as fast as the naïve method.  
In this implementation, we choose for the function &thinsp; $\texttt{f(x)} = \texttt{Sha256}\text{(prefix || x)}\texttt{[:7]}$, &thinsp; and initial value $x_0 = \texttt{prefix}$.  

Here we managed to find a collision in under 11 minutes, with $2^{28}<$ 414 241 682 $< 2^{29}$ iterations.

