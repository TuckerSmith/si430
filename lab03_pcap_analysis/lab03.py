#!/usr/bin/env python3
import struct

def showpkts(data):
    
    # read over global header
    # pcap global header is always 0x18 bytes
    #first packet offset = 24 = 0x18
    #chop off global header

    #global header = 0x18
    data = data[0x18:]
    file_len = len(data)

    #data = data[0x10:]
    #just added the while loop. the first packet works without it.

    '''
    print("packet header:")
    for i in range(16):
        print("{:02x} ".format(data[i]), end="")
        if(i == 7):
            print(" ", end="")
    print()
    data_length = int.from_bytes(data[12:16], byteorder='little') 
    print(f"the data length is {data_length:02x}")
    '''

    #data = data[0x10:]
    while(file_len > 0x10):
        #packet header = 0x10
        
        data_length = int.from_bytes(data[12:16], byteorder='little')
        #print(f"the data length is {data_length:02x}")

        data = data[0x10:]


        print("data:")
        
        for loc in range(0x0, min(data_length, len(data)), 0x10):

            for i in range(16):
                if loc + i >= data_length:
                    break
                print("{:02x} ".format(data[loc + i]), end="")
                if(i == 7):
                    print(" ", end="")
            print()

        data = data[data_length:]
        file_len = len(data)


def showpkts_Eth(data):

    #global header = 0x18
    data = data[0x18:]
    file_len = len(data)

    #data = data[0x10:]
    #just added the while loop. the first packet works without it.

    '''
    print("packet header:")
    for i in range(16):
        print("{:02x} ".format(data[i]), end="")
        if(i == 7):
            print(" ", end="")
    print()
    data_length = int.from_bytes(data[12:16], byteorder='little') 
    print(f"the data length is {data_length:02x}")
    '''

    #data = data[0x10:]
    while(file_len > 0x10):
        #packet header = 0x10
        
        data_length = int.from_bytes(data[12:16], byteorder='little')
        #print(f"the data length is {data_length:02x}")

        data = data[0x10:]
        dst_MAC = int.from_bytes(data[0:6])
        src_MAC = int.from_bytes(data[6:12])
        eth_type = int.from_bytes(data[12:14])

        print(f"the dst mac is {dst_MAC:x}")
        print(f"the src mac is {src_MAC:x}")
        print(f"the type is {eth_type:04x}")

        

        print("data:")
        
        for loc in range(14, min(data_length, len(data)), 0x10):

            for i in range(16):
                if loc + i >= data_length:
                    break
                print("{:02x} ".format(data[loc + i]), end="")
                if(i == 7):
                    print(" ", end="")
            print()

        data = data[data_length:]
        file_len = len(data)




def main():
    data = open("udp.pcap", "rb").read()
    showpkts_Eth(data)


if __name__ =="__main__":
     main()


    