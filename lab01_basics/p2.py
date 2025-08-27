#p2.py
import sys

try:
    #open file
    f = open(sys.argv[1], "rb")
    b = f.read()

    #iterate by 0x10
    for loc in range(0x0, len(b), 0x10):
        print("{:08x}  ".format(loc), end="") #https://www.geeksforgeeks.org/how-to-add-leading-zeros-to-a-number-in-python/

        #print bytes
        l = 16

        for i in range(16):
            if loc + i >= len(b):
                l = loc - 1
                break
            print("{:02x} ".format(b[loc + i]), end="")

        #print white space
        for i in range(16 - loc - l):
            print("   ", end="")   


        #print readable
        chunk = b[loc:(loc+l)].decode()
        print(" |", end="")
        for c in chunk:
            if(ord(c) < 32):
                print('.', end="")
            else:
                print(f"{c}", end="")
        
        print("|")

        #file size
    print("{:08x}  ".format(len(b)))

except OSError:
    print("file not found :-(")
    exit(0)

