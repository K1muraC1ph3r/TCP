# create standard multithreaded TCP server
import socket
import threading

IP = '0.0.0.0'  # listen on all available network interfaces
PORT = 9998

def main():
    # AF_INET = IPv4, SOCK_STREAM = TCP
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((IP, PORT))  # attach the socket to the IP/port
    server.listen(5)         # allow up to 5 queued connections
    print(f'[*] Listening on {IP}:{PORT}')

    while True:
        client, address = server.accept()  # block until a client connects
        print(f"[*] Accepted connection from {address[0]}:{address[1]}")
        # spin up a new thread for each client so the server stays non-blocking
        client_handler = threading.Thread(target=handle_client, args=(client,))
        client_handler.start()

def handle_client(client_socket):
    with client_socket as sock:
        request = sock.recv(1024)  # read up to 1024 bytes from the client
        print(f'[*] Received: {request.decode("utf-8")}')
        sock.send(b'ACK')          # send acknowledgement back to the client
        
if __name__ == "__main__":
    main()