### The worlds simplest TCP client or web browser
# creates a socket, connects to a web server, sends an HTTP GET request,
#    and prints the response data.
# Importing the socket module to create a TCP client
# created by Zdrec



import socket
print(socket.__file__)
# This code snippet demonstrates how to create a simple TCP client that connects to a web server, sends an HTTP GET request,
#    and prints the response data.
mysock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
mysock.connect(('data.pr4e.org', 80)) # domain name and port number
cmd = 'GET http://data.pr4e.org/romeo.txt HTTP/1.0\r\n\r\n'.encode()  # HTTP request to fetch a file # reate new line twice
mysock.send(cmd)
while True:
    data = mysock.recv(512)
    if len(data) < 1:
        break
    print(data.decode(), end='')
mysock.close()
# Note: This code connects to a web server, sends an HTTP GET request,
