from Crypto.PublicKey import RSA
from math import gcd, ceil
import subprocess
# Import pkcs1.py from a ddifferent folder
import sys
import os
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
from pkcs1 import i2osp, eme_pkcs1_decode, key_length



# First we extract the public components from the public keys
def extract_RSA_param(file_pubKey) :
    f = open(file_pubKey)
    pubKey_pem = f.read()
    pubKey = RSA.import_key(pubKey_pem)
    return pubKey.n, pubKey.e

n1, e1 = extract_RSA_param("pubKey1.pem")
n2, e2 = extract_RSA_param("pubKey2.pem")
n3, e3 = extract_RSA_param("pubKey3.pem")


# We check CRT conditions
assert e1 == e2 == e3 == 3, "Exponents are not equal to 3"
assert gcd(n1,n2) == gcd(n1, n3) == gcd(n2, n3) == 1, "Moduli are not coprime"
print("CRT conditions verified")


# Ciphertexts found
c1= 0x8b94efce6b238dda1441fb0053f43bcf4e5ad78a91f3196df67f51f163398124c832f54616b4148b36e7320390fc09079ba49a23d9fdd49996df6fd68e4ae7d168313585b15ea8841030d2c0267048a2a415195abc6236057f4c3b93bcdb55e34d01bb7c11aecd565756ac2085ce3326f0306911a92c092492a6e889ca3993d8b99be176d3c31bcde33817e0e63d71c5b127adf11a741ef7eb8c5789656b62b291d2b7d322a77d32178882ce4e5f509fbc13fe8b595c253038b8da4ed55dbb1782b7738658017037e5a17da836ae1888ef621ecfa0d2aa36a43b2862d1decca60b0efa2e62dd3b45c3d841c3db9a45049b4a2e0287e362cc6424cffcbef550ec
c2= 0x085363999de763e0ba0ff7e314177b2ab82c2bd2eb67315e61872a0f413307001e051c7056246c7009816b990cd20ff57d7419031d6fe7f13891a73ddcb53d1dd42f9cc89fc2ef2e90fbafae5b02fb0b74a52b614fc8b75de959088dcbe3bd7753f38dc26491cd5f0a30cbf69a9229f5a5eba389404f56c270971fb402f0e4feda6d97940538b8c6ec00977123a4c40109fdf27e9abe9e3be61bfd2ad9e93facef4922062db55a5372e67835998cf8d773638c92a5f2b8ab351a179ee338ffe80c969c84dd74e1b3490e986ec803faaea3632d2b5f21c8c22cdfbbea613181c166414f6d96a0e3b204421faaca2cc3db976d0bcda36dc1d0187be4b19a29ab6c
c3= 0x2d56d224524c3afc8dd78a14d9555e396cab92fed1abfa480fb12b5a59805619b9f60151e5b2af255458ca4ff21300221d248c913c404255245db087a55b3069592ed33736615b893c741eb4b34224e9071921c2592af883e70ca24500903d78b7c726481528c6d7fd1ae74eae0a67c21ad47afe6d920769583e55a85209262c8cd3f45389168caf3c808623a9563fd997ea9e552d28e7955284de5200809a23787015a906eb37c4f2a578245d9ce0d08509f2213db450841909c8ff10efaaab2f5d8b7b354a82905963ca8c066db2cb1bb403f85e7903679ffb10d2cb19dc2e8a618ac86c6a6d5929bba5961f3f363278e4b9dd8de3a47a3477457874f8a716

# Compute m**3 with CRT
N = n1*n2*n3
m3 = 0
for n,c in (n1,c1), (n2,c2), (n3,c3) :
    y = N//n
    m3 += c * y * pow(y, -1, n)

m3 = m3 % N
assert m3 < N, "cubic root is not computable : m**3 >= N"



# As m**3 < N, we can compute sqrt(m**3) mod N = sqrt(m**3)
def newton_cubic_root_int(value) :
    # For our first estimation, we divide the bit length by 3
    L = value.bit_length()
    estimate = 1 << ceil(L/3)
    while(True) :
        new_estimate = estimate - (estimate**3 - value)//(3 * estimate**2)
        
        # Check convergence
        if new_estimate == estimate :
            # estimate might be slighty over the wanted value due to euclidian division
            while estimate**3 > value:
                estimate -= 1
            return estimate
        
        estimate = new_estimate



m = newton_cubic_root_int(m3)
print("\nNewton iteration cubic root :", hex(m))
assert m**3 < N, "m**3 obtained is superior to N"
k = key_length(n1)
m_bytes = i2osp(m, k)
# The plaintext was encoded in RSA PKCS #1 v1.5
plaintext_bytes = eme_pkcs1_decode(m_bytes, k)
print("\nDecoded plaintext :\n", plaintext_bytes)