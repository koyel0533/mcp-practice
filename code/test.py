import sys
print(sys.version_info)
import socket
host=input("enter host ip address:")

try:
    addr=socket.gethostbyname(host)
    print("ip address:",addr)
except socket.gaierror as e:
    print("host not found",e)
