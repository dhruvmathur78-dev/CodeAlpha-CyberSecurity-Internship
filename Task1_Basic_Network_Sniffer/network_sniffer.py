# Import required libraries
from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP
from scapy.packet import Raw
from datetime import datetime

# Counter to keep the count of packets
packet_count = 0



def process_packet(packet):
    global packet_count
    packet_count += 1

# To check if packet containing any IP layer
    if packet.haslayer(IP):

        print("\n" + "=" * 60)
        print(f"Packet #{packet_count}")

        print(f"Time           : {datetime.now().strftime('%H:%M:%S')}")

        print(f"Source IP      : {packet[IP].src}")
        print(f"Destination IP : {packet[IP].dst}")
 # Identify the protocol layer
        if packet.haslayer(TCP):
            protocol = "TCP"
        elif packet.haslayer(UDP):
            protocol = "UDP"
        elif packet.haslayer(ICMP):
            protocol = "ICMP"
        else:
            protocol = "Other"

        print(f"Protocol       : {protocol}")
# Display the payload if available
        if packet.haslayer(Raw):
            payload = packet[Raw].load
            print(f"Payload        : {payload[:50]}")
        else:
            print("Payload        : No Payload")

        print("=" * 60)


sniff(prn=process_packet, count=10)