# project.py
# name: Tucker Smith
import Cryptodome
from Cryptodome.Cipher import AES
import Cryptodome.Util
from Cryptodome.Util.Padding import pad
from Cryptodome.Util.Padding import unpad
import Cryptodome.Util.Padding

##############################################  PART 1  ##########################################

# read in_plain_file, encrypt the data, and store the ciphertext in out_cipher_file
def encrypt_ecb(in_plain_file, out_cipher_file, key):
    #make the cipher
    cipher = AES.new(key=key, mode=AES.MODE_ECB)
    
    #open it
    with open(in_plain_file, "rb") as f:
        plaintext = f.read()
    
    #pad it
    padded_data = pad(plaintext, AES.block_size)

    #encrypt it
    ciphertext = cipher.encrypt(padded_data)

    #write it
    with open(out_cipher_file, "wb") as f:
        f.write(ciphertext)
    

# read in_cipher_file, decrypt the ciphertext, and store the plaintext in out_plain_file
def decrypt_ecb(in_cipher_file, out_plain_file, key):
    #make the cipher
    cipher = AES.new(key=key, mode=AES.MODE_ECB)

    #open it
    with open(in_cipher_file, "rb") as f:
        ciphertext = f.read()

    #decrypt it
    padded_plaintext = cipher.decrypt(ciphertext)

    #unpad 
    plaintext = unpad(padded_plaintext, AES.block_size)

    #write it
    with open(out_plain_file, "wb") as f:
        f.write(plaintext)

# read normal_bmp_file and in_cipher_file, fix the header in the ciphertext and
# store the results in out_cipher_bmp_file
def fix_bmp_header(normal_bmp_file, in_cipher_file, out_cipher_bmp_file):
    header = open(normal_bmp_file, "rb").read(54)    # read the bmp header from the bmp file
    data = open(in_cipher_file, "rb").read()[54:]     # read the ciphertext data part
    open(out_cipher_bmp_file, "wb").write( header + data ) # write header+data into output_ecb.bmp



##############################################  PART 2  ##########################################
def encrypt_cbc(in_plain_file, out_cipher_file, key, iv):
    cipher = AES.new(key=key, mode=AES.MODE_CBC, iv=iv)

    #open it
    with open(in_plain_file, "rb") as f:
        plaintext = f.read()
    
    #pad it
    padded_data = pad(plaintext, AES.block_size)

    #encrypt it
    ciphertext = cipher.encrypt(padded_data)

    #write it
    with open(out_cipher_file, "wb") as f:
        f.write(ciphertext)

def decrypt_cbc(in_cipher_file, out_plain_file, key, iv):
    cipher = AES.new(key=key, mode=AES.MODE_CBC, iv=iv)

    #open it
    with open(in_cipher_file, "rb") as f:
        ciphertext = f.read()

    #decrypt it
    padded_plaintext = cipher.decrypt(ciphertext)

    #unpad 
    plaintext = unpad(padded_plaintext, AES.block_size)

    #write it
    with open(out_plain_file, "wb") as f:
        f.write(plaintext)

def encrypt_ctr(in_plain_file, out_cipher_file, key, ctr):
    nonce1 = ctr[:8]
    iv1 = int.from_bytes(ctr[8:], byteorder='big')
    
    cipher = AES.new(key=key, mode=AES.MODE_CTR, nonce=nonce1, initial_value=iv1)
    
    #open it
    with open(in_plain_file, "rb") as f:
        plaintext = f.read()
    
    #pad it
    #padded_data = pad(plaintext, AES.block_size)

    #encrypt it
    ciphertext = cipher.encrypt(plaintext)

    #write it
    with open(out_cipher_file, "wb") as f:
        f.write(ciphertext)

def decrypt_ctr(in_cipher_file, out_plain_file, key, ctr):
    nonce1 = ctr[:8]
    
    iv1 = int.from_bytes(ctr[8:], byteorder='big')
    cipher = AES.new(key=key, mode=AES.MODE_CTR, nonce=nonce1, initial_value=iv1)
    
     #open it
    with open(in_cipher_file, "rb") as f:
        ciphertext = f.read()

    #decrypt it
    plaintext = cipher.decrypt(ciphertext)

    #unpad 
    #plaintext = unpad(padded_plaintext, AES.block_size)

    #write it
    with open(out_plain_file, "wb") as f:
        f.write(plaintext)




##############################################  PART 3  ##########################################
def pad2(data):
    n = len(data)
    if (n%16 == 0):
        dif = (16)
    else:
        dif = 16 - (n % 16)

    padding = dif.to_bytes(length=1) * dif
    return data + padding
    

def unpad2(data):
    n = len(data)
    if (n%16 != 0):
        print("padding error!")
        return
    
    dif = data[n-1]
    #print(f"dif is {dif}")

    for i in range(n-1, n-dif-1, -1):
        if data[i] != dif:
            print("padding error!")
            return
    return data[:-dif]
        #print(f"{data[i]} ", end="")
    