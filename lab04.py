#!/usr/bin/env python3
import struct

def ip_string_from_bytes(bytes):
    addr = ""
    for i in range(4):
        addr += str(bytes[i])
        if i < 3:
            addr += "."
    return addr

# print bytes as mac address
def MAC_string_from_bytes(addr):
    ret = ""
    for i in range(len(addr)):
        ret += "{:02x}".format(addr[i])
        if(i < len(addr)-1):
            ret += ":"
    return ret

#prints packets from .pcap
#from part 1
def showpkts(data):

    #pcap global header is always 0x18 bytes
    #global header = 0x18
    data = data[0x18:]

    #calculate file length
    file_len = len(data)

    while(file_len > 0x10):
        #calculate packet length
        data_length = int.from_bytes(data[12:16], byteorder='little')
        
        #don't need to print header
        data = data[0x10:]
        
        #print data from each packet
        print("data:")
        for loc in range(0x0, min(data_length, len(data)), 0x10):

            #print 16 bytes per row
            for i in range(16):
                if loc + i >= data_length:
                    break
                print("{:02x} ".format(data[loc + i]), end="")
                if(i == 7):
                    print(" ", end="")
            print()

        #trim data to start at next packet, update length
        data = data[data_length:]
        file_len = len(data)
        print()



#prints ethernet frames
#from part 2
def showpkts_Eth(data):

    #global header = 0x18
    data = data[0x18:]
    file_len = len(data)

    #print packets/frames while there are still at least 0x10 bytes
    #to process.
    while(file_len > 0x10):
        
        #extract packet length
        data_length = int.from_bytes(data[12:16], byteorder='little')
       
        data = data[0x10:]      #don't need to print header
        dst_MAC = data[0:6]     #extract dst mac from bytes
        src_MAC = data[6:12]    #extract src mac from bytes
        eth_type = data[12:14]  #extract type from bytes

        #print information
        print(f"Dst-MAC= {MAC_string_from_bytes(dst_MAC)}")
        print(f"Src-MAC= {MAC_string_from_bytes(dst_MAC)}")
        print(f"Type= ", end="")

        #print type bytes
        for i in range(2):
            print("{:02x} ".format(eth_type[i]), end="")
        print()

        
        #print bytes from data section, 16 / 0x10 bytes per line
        print("data:")        
        for loc in range(14, min(data_length, len(data)), 0x10):

            for i in range(16):
                if loc + i >= data_length:
                    break
                print("{:02x} ".format(data[loc + i]), end="")
                if(i == 7):
                    print(" ", end="")
            print()

        #trim data to start at next packet, update length
        data = data[data_length:]
        file_len = len(data)

        print()


#prints ethernet frames
#from part 2
def showpkts_IP(data):

    #global header = 0x18
    data = data[0x18:]
    file_len = len(data)

    #print packets/frames while there are still at least 0x10 bytes
    #to process.
    while(file_len > 0x10):
        
        #extract packet length
        data_length = int.from_bytes(data[12:16], byteorder='little')
       
        data = data[0x10:]      #don't need to print header
        dst_MAC = data[0:6]     #extract dst mac from bytes
        src_MAC = data[6:12]    #extract src mac from bytes
        eth_type = data[12:14]  #extract type from bytes
        version = data[14:15]
        IHL = int.from_bytes(data[14:15]) & 15      #last 4 bits
        type_of_service = data[15:16]
        total_length = int.from_bytes(data[16:18])
        id = data[18:20]
        flags_and_offset = data[18:20]
        ttl = data[20:21]
        protocol = int.from_bytes(data[23:24])
        checksum = data[22:24]
        src_ip = data[26:30]
        dst_ip = data[30:34]
        options = data[32:35]

        #need to account for padding/alignment on back of udp packets
        if protocol == 17:
            udp_length = int.from_bytes(data[38:40])

        #print information
        print(f"Dst-MAC= {MAC_string_from_bytes(dst_MAC)}")
        print(f"Src-MAC= {MAC_string_from_bytes(src_MAC)}")
        print(f"IHL= {IHL}")
        print(f"Total Length= {total_length}")
        print(f"Src-IP= {ip_string_from_bytes(src_ip)}")
        print(f"Dst-IP= {ip_string_from_bytes(dst_ip)}")
        
        #print bytes from data section, 16 / 0x10 bytes per line
        print("data:")

        raw_payload = data[34:data_length]
        payload = raw_payload.rstrip(b'\x00')

        for loc in range(0, len(payload), 0x10):
            for i in range(16):
                if loc + i >= len(payload):
                    break
                print("{:02x} ".format(payload[loc + i]), end="")
                
                if(i == 7):
                    print(" ", end="")
            print()

        #trim data to start at next packet, update length
        data = data[data_length:]
        file_len = len(data)

        print()


def showpkts_TCP(data, IP1, IP2):
    data = data[0x18:]
    file_len = len(data)

    #print packets/frames while there are still at least 0x10 bytes
    #to process.
    while(file_len > 0x10):
        #IP header stuff
        data_length = int.from_bytes(data[12:16], byteorder='little')
        data = data[0x10:]      #don't need to print header
        dst_MAC = data[0:6]     #extract dst mac from bytes
        src_MAC = data[6:12]    #extract src mac from bytes
        IHL = int.from_bytes(data[14:15], 'big') & 15      #last 4 bits
        total_length = int.from_bytes(data[16:18], 'big')
        protocol = int.from_bytes(data[23:24], 'big')
        src_ip = ip_string_from_bytes(data[26:30])
        dst_ip = ip_string_from_bytes(data[30:34])

        #IP header stuff(starts at data[38])
        src_port = int.from_bytes(data[34:36], 'big')
        dst_port = int.from_bytes(data[36:38], 'big')
        flag = data[47:48]

        #do for IP protocol, and if IPs match given
        if((protocol == 6)  and ((IP1 == src_ip and IP2 == dst_ip) or (IP2 == src_ip and IP1 == dst_ip)) and (flag == b'\x18')):
            print(f"{src_ip}({src_port}) ->  {dst_ip}({dst_port}) :")
            print(f"\t{data[66:min(data_length, len(data))]}")
            
        #trim data to start at next packet, update length
        data = data[data_length:]
        file_len = len(data)

def main():
    data = open("tcp.pcap", "rb").read()
    showpkts_TCP(data, "192.168.172.4", "192.168.172.5")


if __name__ =="__main__":
     main()


    
