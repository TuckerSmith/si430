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



def showpkts_ARP(data):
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
        eth_type = int.from_bytes(data[12:14])  #extract type from bytes

        #arp stuff
        opcode = int.from_bytes(data[20:22])
        sender_hw_addr = data[22:28]
        sender_prot_addr = data[28:32]
        target_hw_addr = data[32:38]
        target_prot_addr = data[38:42]

        #only ARP packets
        if(eth_type == 0x0806):
        #print information
            print("===")
            print(f"Dst-MAC= {MAC_string_from_bytes(dst_MAC)}")
            print(f"Src-MAC= {MAC_string_from_bytes(src_MAC)}")
            #print(f"Type= {eth_type:04x}")
            print(f"Opcode= {opcode}")
            print(f"Sender-HW-Addr= {MAC_string_from_bytes(sender_hw_addr)}")
            print(f"Sender-Prot-Addr= {ip_string_from_bytes(sender_prot_addr)}")
            print(f"Target-HW-Addr= {MAC_string_from_bytes(target_hw_addr)}")
            print(f"Target-Prot-Addr= {ip_string_from_bytes(target_prot_addr)}")
            print("===\n")

        #trim data to start at next packet, update length
        data = data[data_length:]
        file_len = len(data)
        

def main():
    data = open("tcp.pcap", "rb").read()
    showpkts_ARP(data)


if __name__ =="__main__":
     main()


    
