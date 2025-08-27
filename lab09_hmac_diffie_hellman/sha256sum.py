#!/usr/bin/python3
# sha256sum.py

from sys import *
from hashlib import *

def sha256sum(infile):
    with open(infile, "rb") as f:
        data = f.read()
    hash = sha256(data)
    return hash.digest()


if __name__ == '__main__':
    print(f"{sha256sum(argv[1]).hex()}  {argv[1]}")