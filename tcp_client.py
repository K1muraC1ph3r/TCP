#assumptions: connection will always succeed, server expects us to send data first, the server will respond in a timely fashion.
import socket

target_host = "www.google.com"
target_port = 80

# create socket object: AF_INET is IPv4 address or hostname and SOCK_STREAM indicates the TCP client
client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

# connect the client
client.connect((target_host,target_port))

# send data
client.send(b"GET / HTTP/1.1\r\nHost: google.com\r\n\r\n")

# receive data
response = client.recv(4096)

print(response.decode())
client.close()
