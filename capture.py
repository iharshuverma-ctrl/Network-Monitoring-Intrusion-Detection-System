from scapy.all import sniff, IP, TCP, UDP

from shared_data import packet_data
from detector import detect_packet
from database import save_packet


def process_packet(packet):

    packet_data["total"] += 1

    protocol = "OTHER"

    if packet.haslayer(TCP):
        protocol = "TCP"
        packet_data["tcp"] += 1

    elif packet.haslayer(UDP):
        protocol = "UDP"
        packet_data["udp"] += 1

    if packet.haslayer(IP):

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst

        status = detect_packet(source_ip)

        if status == "Alert":
            packet_data["alerts"] += 1

            save_packet(
                source_ip,
                destination_ip,
                protocol,
                status
            )

        print("=" * 60)
        print("Source IP      :", source_ip)
        print("Destination IP :", destination_ip)
        print("Protocol       :", protocol)
        print("Status         :", status)
        print("=" * 60)


def start_capture():
    print("Packet Capture Started...\n")

    sniff(
        prn=process_packet,
        store=False
    )


if __name__ == "__main__":
    start_capture()