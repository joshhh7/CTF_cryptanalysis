# 🕵️ Cryptanalysis problems through CTF

## About this repository
This repository gathers several cryptanalysis problems and their corresponding solutions I found/coded. These problems are given through a **capture the flag** (CTF) game developped by my college professors. The game aims at teaching how to solve cryptographic problems with the use of [OpenSSL](https://openssl-library.org/) software library and **Python** coding.  

## Organization
Each problem has a dedicated folder, in which you will find a README describing the challenge and its solving approach. The folder will also contain the python code that allows us to extract the solutions.

## Formats
Since the CTF game uses OpenSSL, we use and manipulate specific formats for key pairs and signatures which are implemented in OpenSSL. For public and private keys, we use the **PEM (Privacy-Enhanced Mail)** format. For RSA encryptions and signatures, we use the padding format **RSA PKCS #1 v1.5**, designed to prevent trivial malleability attacks. An open-source implementation of RSA PKCS #1 v1.5 was provided by the game and is located in the file [pkcs1.py](./pkcs1.py).

## Cryptanalysis problems
- [PlayStation3 attack on SDSA 🎮](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/PlayStation3_Attack_SDSA)
- [SHA-256 Prefix Collision  💥](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/SHA256_Collision)
- [RSA signature forgery ✒️](https://github.com/joshhh7/CTF_cryptanalysis/tree/main/RSA_Signature_Forgery)