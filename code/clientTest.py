import socket
host="localhost"
port=9999
#socket.AF_INET type 4
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
#socket.AF_INET_6 for type 6

s.connect((host,port))

msg=s.recv(1024)
while msg:
    print("receiving...",msg.decode())
    msg=s.recv(1024)



s.close()
