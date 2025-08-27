# 12wk practicum
# name: Tucker Smith
import Cryptodome
from Cryptodome.Cipher import AES
import Cryptodome.Util
from Cryptodome.Util.Padding import pad
from Cryptodome.Util.Padding import unpad
import Cryptodome.Util.Padding

# part 1
#   Finv(K = 16 byte key, C = 16 byte ciphertext)
#       returns 16 byte decrypted block
#       error: print error, return b""
def Finv(K, C):
    
    
    #check inputs
    if len(K) != 16:
        print("Error! The key must be 16 bytes long.")
        return b""
    if type(K) != bytes:
        print("Error! The key must be a bytes object.")
        return b""
    if type(C) != bytes:
            print("Error! The ciphertext must be a bytes object.")
            return b""
    if len(C) != 16:
        print("Error! The ciphertext must be 16 bytes long.")
        return b""
    

    #make the cipher
    cipher = AES.new(key=K, mode=AES.MODE_ECB)

    #decrypt it
    plaintext = cipher.decrypt(C)

    #return it
    return plaintext
    

# part 2
#   print_cbc_dec(K = 16 byte key, C = 16 byte-multiple ciphertext)
#       no return
#       prints decrypted blocks
def print_cbc_dec(K, C):

    #c0 = initialization vector
    #m1 = F(c1) ^ c0
    #m2 = F(c2) ^ c1
    #m3 = F(c3) ^ c2
    
    #there are len(C) / 16 blocks, including the IV
    #loop through
    for i in range(1, len(C) // 16):
        
        #D = F(C[i]) = Finv(K, C[i])
        D = int.from_bytes(Finv(K=K, C=C[(i*16):(i*16)+16]))

        #M = D ^ C[i-1]
        M = D ^ int.from_bytes(C[((i-1)*16):((i-1)*16)+16])

        #print result
        print(f"D{i} (hex): {D:032x}\nM{i} (hex): {M:032x}\nM{i}: {M.to_bytes(length=16)}\n")
        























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