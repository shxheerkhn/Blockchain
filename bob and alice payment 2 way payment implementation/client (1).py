import socket

def client_program():
    # Host and port (must match server)
    host = "127.0.0.1"
    port = 5000

    # Create socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Connect to server
    client_socket.connect((host, port))

    # Receive message
    data = client_socket.recv(1024).decode()
    print("Message from server:", data)

    # Close connection
    client_socket.close()


if __name__ == '__main__':
    client_program()
