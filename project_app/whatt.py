import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('localhost', 8000))  # Make sure port matches your server
client_socket.send(b"GET / HTTP/1.1\r\nHost: localhost\r\n\r\n")  # Send a simple request
rd = client_socket.recv(5000)  # Runs only when a request comes in
pieces = rd.split('\n')  #  This might be causing issues

#response = client_socket.recv(1024)
print("Server response:", rd.decode())
client_socket.close()
