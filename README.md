<h1> 🕵️ Cryptanalysis problems through CTF</h1>

<h2> About this repository</h2>

This repository gathers several cryptanalysis problems and their corresponding solutions I found/coded. These problems are given through a **capture the flag** (CTF) game developped by my college professors. The game aims at teaching how to solve cryptographic problems with the use of [OpenSSL](https://openssl-library.org/) software library and **Python** coding.<br/>


<h2> Organization </h2>

Each problem has a dedicated folder, in which you will find a README describing the challenge and its solving approach. The folder will also contain the python code that allows us to extract the solutions.<br/>


<h2> Formats </h2>

Since the CTF game uses OpenSSL, we use and manipulate specific formats for key pairs and signatures which are implemented in OpenSSL. For public and private keys, we use the **PEM (Privacy-Enhanced Mail)** format. For RSA encryptions and signatures, we use the padding format **RSA PKCS #1 v1.5**, designed to prevent trivial malleability attacks. An open-source implementation of RSA PKCS #1 v1.5 was provided by the game and is located in the file [pkcs1.py]([./pkcs1.py](https://github.com/joshhh7/CTF_cryptanalysis/blob/main/pkcs1.py)).<br/>


<h2> Cryptanalysis problems </h2>

- <b> RSA related problems</b>
  - [Håstad Broadcast Attack 📢](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/Hastad_Broadcast_Attack)
  - [Shared modulus Attack 👥](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/Shared_Modulus_Eavesdropper)
  - [Shared modulus factorization 🧑‍🤝‍🧑](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/Shared_Modulus_User)
  - [Building a custom RSA key pair 🗝️](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/Custom_RSA_Key)
  - [RSA signature forgery ✒️](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/RSA_Signature_Forgery)
- <b> Discrete logarithm related problems</b>
  - [PlayStation3 attack on SDSA 🎮](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/PlayStation3_Attack_SDSA)
  - [Find Generator of Specified Order 🔄](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/Specified_Order_Generator)
  - [Primality Test and Prime Number Generator 🪄](https://github.com/joshhh7/CTF_cryptanalysis/blob/main/Prime_Test_Generator/README.md)
- <b> Symmetric cryptography related probems</b>
  - [Secure Vault attack 🔒](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/Secure_Vault_Attack)
- <b> Hash functions related problems </b>
  - [SHA-256 Prefix Collision  💥](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/SHA256_Collision)
<!-- Testtt from local -->
