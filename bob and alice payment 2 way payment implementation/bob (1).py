import socket
import hashlib
import json
from datetime import datetime
from cryptography.fernet import Fernet

# Ledger file
LEDGER_FILE = "ledger.json"

def generate_signature(data, owner):
    """Generate a digital signature by hashing data + owner name."""
    content = str(data) + owner
    return hashlib.sha256(content.encode()).hexdigest()

def record_transaction(amount, new_signature):
    """Append simplified transaction to ledger.json with timestamp."""
    try:
        with open(LEDGER_FILE, "r") as f:
            ledger = json.load(f)
    except FileNotFoundError:
        ledger = []

    transaction = {
        "DataValue": amount,
        "NewSignature": new_signature,
        "Timestamp": datetime.now().isoformat()
    }

    ledger.append(transaction)

    with open(LEDGER_FILE, "w") as f:
        json.dump(ledger, f, indent=4)

def client_program():
    # Initial balance
    bob_balance = 0

    host = "127.0.0.1"
    port = 5005
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host, port))

    # Receive Fernet key + encrypted transfer
    data = client_socket.recv(4096)
    key, encrypted_message = data.split(b"||")
    cipher = Fernet(key)

    # Decrypt message
    decrypted_message = cipher.decrypt(encrypted_message).decode()
    coin_value, old_signature = decrypted_message.split(":")

    # Bob receives coin
    bob_balance += int(coin_value)

    # Generate Bob's new signature
    new_signature = generate_signature(coin_value, "Bob")

    # Record transaction in ledger.json
    record_transaction(coin_value, new_signature)

    print("\n📌 TRANSACTION RECEIVED")
    print(f"Bob Balance   = {bob_balance}, Signature = {new_signature}")

    client_socket.close()

if __name__ == '__main__':
    client_program()
