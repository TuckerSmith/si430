from dh import *

g = 4
p = 23
(A, a) = sendA(g, p)
print(f"(A, a): ({A}, {a})")

print("sendA(g, p): ", sendA(g, p))

(B, b) = sendB(g, p)
print(B, b)
print(sendB(g, p))

(A, a) = sendA(g, p); (B, b) = sendB(g, p); Ka = keyA(g, p, A, a, B); Kb = keyB(g, p, B, b, A)
print(Ka == Kb); 
print(Ka)

(A, a) = sendA(g, p); (B, b) = sendB(g, p); Ka = keyA(g, p, A, a, B); Kb = keyB(g, p, B, b, A)
print(Ka == Kb)
print(Ka)

g = generator()
p = prime()
(A, a) = sendA(g, p); (B, b) = sendB(g, p); Ka = keyA(g, p, A, a, B); Kb = keyB(g, p, B, b, A)
print(Ka == Kb)
print(Ka)

(A, a) = sendA(g, p); (B, b) = sendB(g, p); Ka2 = keyA(g, p, A, a, B); Kb2 = keyB(g, p, B, b, A)
print(Ka2 == Kb2)
print(Ka == Ka2)

(A, a) = sendA(g, p); (B, b) = sendB(g, p); Ka2 = keyA(g, p, A, a, B); Kb2 = keyB(g, p, B, b, A)
print(Ka2 == Kb2)
print(Ka == Ka2)

