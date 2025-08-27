from math import gcd
from rsa import *
from Cryptodome.Util.number import getPrime
from Cryptodome.Random.random import randrange
from Cryptodome.PublicKey import RSA
from Cryptodome.Cipher import PKCS1_OAEP
from Cryptodome.Hash import SHA256

#gcd()
#pow()

#checks if the public key e is good.
def is_e_good(e, p, q):
    n = p*q
    phi_n = (p-1)*(q-1)
    if gcd(e, phi_n) == 1:
        return True
    else:
        return False
    

#computes the secret key d from (e, p, q)
def compute_d(e, p, q):
    phi_n = (p-1)*(q-1)
    d = pow(e, -1, phi_n)
    return d


#implements the RSA key generation algorithm
def gen(bit_len):
    p = getPrime(bit_len//2)
    q = getPrime(bit_len//2)

    n = p*q
    phi_n = (p-1)*(q-1)
    
    for i in range(2, p*q):
        if is_e_good(i, p, q):
            e = i
            break
        elif i == p*q-1:
            print("e not found!")


    d = compute_d(e, p, q)

    pk = (n, e)
    sk = (n, d)
    return (pk, sk)


def enc(pk, m):
    n = pk[0]
    e = pk[1]

    #enc(m) = m^e % n
    return pow(m, e, n)


def dec(sk, c):
    n = sk[0]
    d = sk[1]

    #dec(enc(m)) = c^d % n
    return pow(c, d, n)
    

def dec_oaep(n, e, d, c):   #c is bytes
    try:
        
        key = RSA.construct((n, e, d))
        cipher = PKCS1_OAEP.new(key)
        message = cipher.decrypt(c)
        return message
    except:
        print("OAEP: decryption error!")
        return b""
    pass


def enc_oaep(pk, m):    #m is bytes
    n = pk[0]
    e = pk[1]

    key = RSA.construct(pk)
    cipher = PKCS1_OAEP.new(key)
    ciphertext = cipher.encrypt(m)

    return ciphertext



#############part 5##################
#verification of Full Domain Hash
def verify(pk, bytes_data, signature):
    n = pk[0]
    e = pk[1]

    h = SHA256.new()
    h.update(bytes_data)
    hash = h.digest()
    print(f"Hash of the data (bytes): {hash}")
    print(f"Hash of the data (number): {int.from_bytes(hash)}")


    M2 = pow(signature, e, n)

    
    if (M2 == int.from_bytes(hash)):
        return True
    else:
        return False
    

#############part 6##################
def sign(sk, bytes_data):
    #sign_sk(m) = dec_sk(m)
    n = sk[0]
    d = sk[1]

    h = SHA256.new()
    h.update(bytes_data)
    hash = h.digest()

    return pow(int.from_bytes(hash), d, n)
