from rsa import *
p = 3
q = 5
for e in range(2, p*q):
    if is_e_good(e, p, q):
        d = compute_d(e, p, q)
        print("e=", e, " , d=", d)