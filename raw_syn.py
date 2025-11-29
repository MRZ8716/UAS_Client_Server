import socket
import struct

source_ip = "192.168.1.39"   # GANTI dengan IP kamu
dest_ip   = "192.168.1.1"    # GANTI target (misal router / localhost)
source_port = 12345
dest_port   = 80

# ========= CHECKSUM FUNCTION =========
def checksum(data):
    s = 0
    for i in range(0, len(data), 2):
        w = (data[i] << 8) + data[i+1]
        s += w
    s = (s >> 16) + (s & 0xffff)
    return ~s & 0xffff

# ========= IP HEADER =========
ip_ver = 4
ip_ihl = 5
ip_tos = 0
ip_tot_len = 40
ip_id = 54321
ip_frag = 0
ip_ttl = 64
ip_proto = socket.IPPROTO_TCP
ip_check = 0
ip_saddr = socket.inet_aton(source_ip)
ip_daddr = socket.inet_aton(dest_ip)

ip_ihl_ver = (ip_ver << 4) + ip_ihl

ip_header = struct.pack(
    "!BBHHHBBH4s4s",
    ip_ihl_ver,
    ip_tos,
    ip_tot_len,
    ip_id,
    ip_frag,
    ip_ttl,
    ip_proto,
    ip_check,
    ip_saddr,
    ip_daddr
)

# ========= TCP HEADER =========
tcp_seq = 1000
tcp_ack = 0
tcp_doff = 5
tcp_flags = 0x02   # SYN
window = 8192
urgent_ptr = 0

tcp_offset_res = (tcp_doff << 4) + 0
tcp_header = struct.pack(
    "!HHLLBBHHH",
    source_port,
    dest_port,
    tcp_seq,
    tcp_ack,
    tcp_offset_res,
    tcp_flags,
    window,
    0,
    urgent_ptr
)

# ========= PSEUDO HEADER =========
pseudo = struct.pack(
    "!4s4sBBH",
    ip_saddr,
    ip_daddr,
    0,
    socket.IPPROTO_TCP,
    len(tcp_header)
)

tcp_checksum = checksum(pseudo + tcp_header)

# insert checksum
tcp_header = struct.pack(
    "!HHLLBBH",
    source_port,
    dest_port,
    tcp_seq,
    tcp_ack,
    tcp_offset_res,
    tcp_flags,
    window
) + struct.pack("H", tcp_checksum) + struct.pack("!H", urgent_ptr)

# ======== FINAL PACKET =========
packet = ip_header + tcp_header

# ======== SEND RAW PACKET ======
sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_RAW)
sock.sendto(packet, (dest_ip, 0))

print("[+] TCP SYN packet sent")
