p = 3
q = 5
from rsa import *
for e in range(2, p*q):
    if is_e_good(e, p, q): 
        print(e, "is good")