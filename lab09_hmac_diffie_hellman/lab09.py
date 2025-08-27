#!/usr/bin/python3
# lab09.py

from sys import *
import hashlib
import hmac


#computes the HMAC of a given key and data
def computeHMAC(key, data): #both args bytes
    h = hmac.new(key=key, msg=data, digestmod=hashlib.sha256)
    return h.digest()


