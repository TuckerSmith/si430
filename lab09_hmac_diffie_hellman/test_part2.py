#!/usr/bin/python3
from dh import *
from data import *

#########run 1
print("run 1")
g = 4
p = 23
a = 4
A = 3
b = 6
B = 2

Ka = keyA(g, p, A, a, B)
print("Ka is", Ka)
print()

Kb = keyB(g, p, B, b, A)
print("Kb is", Kb)
print()



#########run 2
print("run 2")
p = prime()
g = generator()

Ka = keyA(g, p, A, a, B)
print("Ka is", Ka)
print()

Kb = keyB(g, p, B, b, A)
print("Kb is", Kb)
print()