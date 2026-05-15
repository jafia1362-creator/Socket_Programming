import socket
c =  socket.socket()
c.connect(('localhost',9999))
name=input ("Enter Your  Father Name")
c.send(bytes(name,'utf-8'))
print(c.recv(1025).decode())