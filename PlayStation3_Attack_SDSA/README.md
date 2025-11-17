# PlayStation3 attack on SDSA 🎮

## I &thinsp;SDSA description

### I.1&emsp;SDSA and DSA key pairs
Schnorr Digital Signature Algorithm (SDSA) is a signture scheme which uses the same key pair structure as the DSA signature scheme. (S)DSA keys are defined in a cyclic group with :
 - $p$ a prime number (2048 bits)
 - $g$ a generator  
 - $q$ another prime number  (256 bits)  
 - the group is composed of powers of $g \pmod p$ such that $q$ is the order of the group
 - The Private key is an integer $x < q$
 - The Public key is an element of the group $h := g^x \pmod p$


### I.2&emsp;SDSA signature scheme
To sign a message $M$ with a private key $x$, the SDSA algorithm does the following :
> 1.  &emsp; Choose &thinsp; $k \leftarrow \{0, \dots, q-1\}$ &thinsp; uniformly at random
> 2.  &emsp; Compute &thinsp; $r := g^k \pmod p$
> 3.  &emsp; Compute &thinsp; $c := \text{sha256}(M || r)$ &thinsp; with $r$ encoded over 2048 bits
> 4.  &emsp; Compute &thinsp; $s := k + c\cdot x \pmod q$
> 5.  &emsp; Signature is the couple $(c,s)$, &thinsp; represented as a sequence of 2 integers in [ASN.1](https://fr.wikipedia.org/wiki/ASN.1).  

The signature verification process must first decode the signature and retrieve the integers $c$ and $s$. Then it does the following :
> 1.  &emsp; Compute &thinsp; $r = g^s \cdot h^{-c} \pmod p$
> 2.  &emsp; Signature is valid if $c == \text{sha256}(M || r)$


## II &thinsp;Vulnerability
A vulnerability arises if when signing two different messages $M_1$ and $M_2$, we use the same nounce $k$ and get the two following signatures :  
>Sign($M_1$)  
>&emsp; $k \leftarrow \{0, \dots, q-1\}$ uniformly at random  
>&emsp; $r := g^k \pmod p$  
>&emsp; $c_1 := \text{sha256}(M_1 || r)$  
>&emsp; $s_1 := k + c_1\cdot x \pmod q$  
>&emsp;Return $(c_1,s_1)$

>Sign($M_2$)  
>&emsp; $c_2 := \text{sha256}(M_2 || r)$  
>&emsp; $s_2 := k + c_2\cdot x \pmod q$  
>&emsp;Return $(c_2,s_2)$

## III &thinsp;Attack approach
In the context described just above, we can recover the private key $x$ from the two signatures as such :  
>Compute &thinsp; $n := s_1 - s_2 = x\cdot(c_1 - c_2)$  
>Compute &thinsp; $d := (c_1 - c_2)^{-1} \pmod q$  
>Recover &thinsp; $x = n\cdot d \pmod q$

## IV &thinsp; [Playstation3 attack](https://medium.com/@deeprnd/decoding-the-playstation-3-hack-unraveling-the-ecdsa-random-generator-flaw-e9074a51b831)

In 2010, this attack was done on Sony's gaming console Playstation3, which used the Elliptic Curve Digital Signature Algorithm (ECDSA). ECDSA is a variant of DSA and SDSA that uses elliptic curves. In particular, it posesses the same vulnerability as its two variants, where you can recover the private key if the same nounce is used for all signatures. Sony's implementation did have this vulnerability, and hackers could freely download and play games without buying them.
