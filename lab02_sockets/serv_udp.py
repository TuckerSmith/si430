#!/usr/bin/python3
# serv_tcp.py

import socket
import sys
import select

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) #   https://wiki.python.org/moin/UdpCommunication 
sock.bind(("0.0.0.0",8000))
#sock.listen()
#(newsock, addr) = sock.accept()
#print("connection from", addr)

while True:
    #data, newsock = sock.recvfrom(1024)
    newsock = sock
    socklist = [newsock, sys.stdin]  ## focus here!!!
    (r_sockets, w_sockets, e_sockets) = select.select(socklist, [], [])

    if e_sockets:     ## an error took place --> stop the loop
        break

    if newsock in r_sockets:   # we have something to read from new sock!
        data, addr = newsock.recvfrom(1024)
        #data = data.decode()[:-1]
        if not data:  # no data means the connection has been closed.
            break
        
        print(f"From {addr}: {data}")

    if sys.stdin in r_sockets:  # we have something to read from sys.stdin!
        s = sys.stdin.readline()    #.strip()  # we need to use the low-level function readline()
        if s == "quit\n":
            break
        newsock.sendto(s.encode(), addr)


    
sock.close()