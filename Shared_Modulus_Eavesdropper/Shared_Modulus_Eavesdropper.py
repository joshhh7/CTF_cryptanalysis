from sympy import gcdex
from math import gcd
# Import pkcs1.py from a ddifferent folder
import sys
import os
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
from pkcs1 import i2osp, eme_pkcs1_decode, key_length




# Available data
e1 = 0x71c2caef7cbd7e7960c63f9358227c31000000003efbe01344850cfbef81
e2 = 0x282b71c03822383bae7424917a8d9965000000003efbe01344850cfbef81

c1 = 0x38174d10284e2527f267b7b032207734f7b0fceec3ad79fec3a0e6a1166d5f53faec86c69beb7b464d47eb15eaabd1304aed1bed1a4f9bc6b4eed6ccd497df717e6dea9493cdc063208f774d3951df70f83aaeca475769e0582e5814e1fc2387e14e8bb3c221205aabe373e87ec45a5605a00689808174435f37c050c37e3b416c7204f274f1a381ac6e6e5f4f60be2be9a1fb5ad64ec46470cbac85a5ceed4e6c0c1aebf18a5345f5b7e5f4b31866b102414ad3ce1d5b3243c9867c91de67903f1f37a3fdd6c8d5c96a7125bc4f6c3eecac02cd750c49e616db60e1b34c822318ee77295d6261d638bc0c4df724f12c0e3ca0b0394d17b4cc1761e8a2fe5810
c2 = 0xca1d8c4c159e185fd045261ebe4a2040a8e58164414cc7807c791ae386cb4979993cbb777d7cf09dd680363258f6ae203704a77fee272e0572b635b09e25028b1ead68883e85db5d01dd59e7733c004cd2ece5d720a5394b6708a70880c90ef1af8e660ce0298ff875d6f8999dfe9621908f4c2913f67484c58ec47f68674ab3f9b7ab56ce52394e8afef836c40e28dbcc80038d57d2bad7cf44b7f4fcba2427d82c627bd15a44d512ad2439a6243fdc54cc5b0f3f8ac67481771ca2c8b7fda9b6b5608a7844575e62e5b27dc5facb7d48b6f0fa62d12d2c09fb0439c664550a290ab96b5317e426180587894d0337bcb7c4f1c2553e315fee59ed3bea13ff12
N = 0x00e7e056b1f6b94fbdb2e1c2827ce46a5318459ece0e92413e5916706bf8e60de271ae18e4ad434c4bba91bea69ed15856178c74b9ed7381929b9df24742ce933db2affc1b6fdc11780b12a219fbab4767f6856833126cdd8b67d7e98c9b09b0a339110b25c0fc31cc30bf5930f8e8f24984acfd7c80c6a9b03366a975433916f0b3ab43c23d6b12eaae394443b375892b102cde9c687cbb0b9e707a74269d62d5e38d9ca0986aacaae439a2cad871ff4fc8c190d4beddd2c8ffc605ca114d5eee47efb99e8195d94738adbe68b002695179b50088dd29c76ea9af5b12bcf9d7c3c3b785544b41e6bc6a46ea7a6bec6dca633589198c04d68c9ebcf91e49433aa3


if gcd(e1, e2) == 1 :
    print("Public exponents e1 and e2 are coprime, we use the special case attack")

    # Compute Bézout coefficients
    u, v, g = gcdex(e1, e2)
    u = int(u)
    v = int(v)

    assert e1 * u + e2 * v == 1, "Computed Bézout coefficients are wrong !!!!"
    print("Bézout coefficients : \nu =", u, "\nv = ", v, "\ngcd = ", g)

    part1 = pow(c1, u, N)
    part2 = pow(c2, v, N)
else :
    print("Public exponents e1 and e2 are not coprime, we use the general case attack")
    t1  = pow(e1, -1, e2)
    t2 = (t1*e1 - 1)//e2

    part1 = pow(c1, t1, N)
    part2 = pow(c2, -t2, N)



# Compute initial message
m = (part1 * part2) % N
length = key_length(N)
m_bytes = i2osp(m, length)
print("\nDecrypted message :")
print(eme_pkcs1_decode(m_bytes, length))