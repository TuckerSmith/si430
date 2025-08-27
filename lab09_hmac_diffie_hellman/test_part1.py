#!/usr/bin/python3
import lab09
key = b"0123456789abcdef"
data = open("pic_original.bmp", "rb").read()
digest = lab09.computeHMAC(key, data)
print(digest)


key = b"my really secret key"
digest = lab09.computeHMAC(key, data)
print(digest)