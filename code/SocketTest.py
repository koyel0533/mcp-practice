import socket
host="localhost"
port=9999
#socket.AF_INET type 4
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
#socket.AF_INET_6 for type 6

#bind the socket with socket and port
s.bind((host,port))

#allow maximum 1 connection to the socket
s.listen(1)

#wait until client accepts connections
c,addr=s.accept()
print("connection coming form",str(addr))

#send message to the client

c.send(b"hello friend ,how are u??")
msg="Bye"

c.send(msg.encode())
c.close()


