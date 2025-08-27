#!/usr/bin/python3
# httpc.py

import socket
import sys
import select

url = sys.argv[1]
if url == None:
    print("provide a URL")
    sys.exit()
try:
    addr = socket.gethostbyname(url)
except socket.error:
    print("can't associate given url with an address")
    sys.exit()

print(f"{url}: {addr}")

sock = socket.socket()
sock.bind((addr,80))

request = f"GET / HTTP/1.1\r\nHost: {url}\r\nAccept-Language: en\r\n"
sock.send(request.encode())

data = sock.recv()
print(data)


sock.close()

# end="\r\n"