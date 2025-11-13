from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization
from math import gcd
from random import randint
from Crypto.PublicKey import RSA


# Available data
N = 0x00b85e7d9eed37966f36ef5f263c79d72bc27a241ab641170bc0d11f536376137d939a1e46d5e876488b13b3bd98c2e92881c780076a652bb0570ede1205b57876ca40a4f84c0d834ed541660d8dc27cc871321202d0d1a7065170dc47594cbc418a6a22bfbf7957abdac0ed04ed3d0ac0c9c380af3f62ea18eda2b413ff209c67dd3e6b07d1ea13b923ad4737bb0cb76b7372f9cc98ab1411048a96211fe9e7d416923713b4a00795237120a44e49cec79854550eda0c4e7037326355eb86ca432a38598b90ab79aea3a38e435f005b81ff3568497e04e941047fb07ea13f10b9b4c519d10a15d50933dc27e5b0a32e92e38b58b8918cb76d8061850b41adbacd
e1 = 0x7f468cf3fa729551dec440eabd84295d000000003efbe01344850cfbef81
d1 = 0x84e55c5b369702c1def8cb6c14809b9e04748d34b5da94713e3d2857a65831a967eddf4ddecdc01b9f3b1f4feb8a9639ac7ca22334a8a9a0b09acf670080d3c25f7564f4c0afc387cb5a612839187abc3d160c03c54c6e8ff94441cabf4d43b87188fff739fc964191a4359afe619dd77462cb6308d4299ab25214b51918a4aaa8f1c97dcabec33b5dbedd542bcc8aad4a83114f0af00511d71a104c2c975b63d60ea54a930f5ab74ec22fc27c06aaade5d198146866b20ec7de44df5f7c1402c6f7c6a3da25c5c3755ef858d4ca6983f1e1b1009fc07ec4b1aafa4dc63237781b630fcf3f8d0d81dbd5546d0823ec106e7a9619f611a629803fa0c8a2858981
e2 = 0x7b6c5f0b83d872a5a3e9d137d66c2347000000003efbe01344850cfbef81


# Factorization algorithm
def factor(N, e, d):
    k = e * d - 1
    while True :
        g = randint(2, N-1)
        t = k
        while t % 2 == 0 :
            t //= 2
            x = pow(g, t, N)
            y = gcd(x-1, N)

            if x > 1 and y > 1 :
                return y, N//y
    
    
# Compute p and q
p, q = factor(N, e1, d1)

# Verify p and q
assert p * q == N, "Wrong factorization of N"



# Recover d2
phi = (p-1)*(q-1)
d2 = pow(e2, -1, phi)

# Reconstruct user 2's private key in PEM format
private_key = RSA.construct((N, e2, d2, p, q))
print("Private key of user 2 recovered :\n")
print(private_key.export_key().decode())