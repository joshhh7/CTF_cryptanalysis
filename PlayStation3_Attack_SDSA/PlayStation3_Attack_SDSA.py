from Crypto.PublicKey import DSA
from Crypto.Signature import DSS
from Crypto.Hash import SHA256
from asn1crypto.core import Sequence, Integer 
import binascii 
from os import system


# Recover group elements from the public key
f = open('pubkey.pem')
key1 = DSA.import_key(f.read())
p = key1.p
q = key1.q
g = key1.g

print("p = ", p)
print("q = ", q)
print("g = ", g)


# Intercepted signatures
signature1 = "3045022100A712BD314F0CEC00B08DF745983B6E1223F59F2F42B5A75E0B867D8B86C2E99102206B6EA6AAF378A9E9DDFECBBB92E95992EAEB5D84E855A876126921238E018B5F"
signature2 = "304402207339D7ABCCCB39038C36882B41C3F334675DD0A34CB44EF036BA54EA871F4A9A022008D115B7912125C89D0A71DD4D1CA22BC6854A3713FF301F095C7AA2CDEDA72B"


# Decode integers c and s from signature in ASN.1
class Signature(Sequence):
    _fields = [
        ('c', Integer),
        ('s', Integer),
    ]

sign1_bytes = bytes.fromhex(signature1)
sign1_asn =Signature.load(sign1_bytes)
c1=(int(sign1_asn['c']))
s1=(int(sign1_asn['s']))

sign2_bytes = bytes.fromhex(signature2)
sign2_asn =Signature.load(sign2_bytes)
c2=int(sign2_asn['c'])
s2=int(sign2_asn['s'])


# We recover x = (s1-s2)(c1-c2)^(-1) mod p
n = (s1 - s2) % q
d = (c1 - c2) % q
d = pow(d, -1, q)
x = (n * d) % q
print("\nRecovered private key x : ", hex(x))



# --------- We sign the challenge provided by the game ------------

# We retrieve the reused nounce k
k = (s1 - c1 * x)%q

challenge = b"dopes pulps creme razes mould"

r = pow(g, k, p)
r_bytes = r.to_bytes(256, 'big')        # r encoded over 2048 bits = 256 bytes (big-endian)

# c = SHA256(M || r_bytes)
h = SHA256.new()
h.update(challenge + r_bytes)
c_int = int(h.hexdigest(), 16) % q  # c modulo q

s = (k + c_int * x) % q

# 5) Encode in DER ASN.1
der = Signature({'c': c_int, 's': s}).dump()

print("\nSignature of challenge :")
print(der.hex())