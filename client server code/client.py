import socket

def start_client():
    host = '127.0.0.1'  
    port = 12345

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client_socket.connect((host, port))
    print("✅ Connected to server.")

    message = "hi"
    client_socket.sendall(message.encode())
    print(f"📤 Sent to server: {message}")

    data = client_socket.recv(1024).decode()
    print(f"📩 Server says: {data}")

    client_socket.close()
    print("🛑 Client closed.")

if __name__ == "__main__":
    start_client()
