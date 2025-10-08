import hashlib
import rsa
from cryptography.fernet import Fernet

class Node:
    def __init__(self, encrypted_data, signature, owner_public_key, encrypted_keys):
        self.encrypted_data = encrypted_data
        self.signature = signature
        self.owner_public_key = owner_public_key
        self.encrypted_keys = encrypted_keys  # {user_name: encrypted_symmetric_key}
        self.next = None

class LinkedList:
    def __init__(self, user_name):
        self.head = None
        self.user_name = user_name
        (pub_key, priv_key) = rsa.newkeys(2048)
        self.public_key = pub_key
        self.private_key = priv_key
        self.symmetric_key = Fernet.generate_key()
        self.cipher_suite = Fernet(self.symmetric_key)

    def sign_data(self, data):
        data_str = str(data)
        hash_value = hashlib.sha256(data_str.encode()).digest()
        signature = rsa.sign(hash_value, self.private_key, 'SHA-256')
        return signature
    
    def verify_signature(self, data, signature, public_key):
        try:
            data_str = str(data)
            hash_value = hashlib.sha256(data_str.encode()).digest()
            rsa.verify(hash_value, signature, public_key)
            return True
        except rsa.VerificationError:
            return False
    
    def add_node(self, data):
        signature = self.sign_data(data)
        encrypted_data = self.cipher_suite.encrypt(str(data).encode())
        encrypted_keys = {self.user_name: rsa.encrypt(self.symmetric_key, self.public_key)}
        new_node = Node(encrypted_data, signature, self.public_key, encrypted_keys)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        print(f"Data {data} added successfully for user {self.user_name}")
        return True
    
    def grant_access(self, target_user_name, target_public_key):
        current = self.head
        while current:
            encrypted_key = rsa.encrypt(self.symmetric_key, target_public_key)
            current.encrypted_keys[target_user_name] = encrypted_key
            current = current.next
        print(f"User {self.user_name} granted access to {target_user_name}")
    
    def access_data(self, target_user, requesting_user_name):
        print(f"User {requesting_user_name} accessing data from {target_user.user_name}:")
        current = target_user.head
        accessed_data = []
        while current:
            if requesting_user_name not in current.encrypted_keys:
                print(f"Access denied to node for {requesting_user_name}")
            else:
                try:
                    encrypted_key = current.encrypted_keys[requesting_user_name]
                    symmetric_key = rsa.decrypt(encrypted_key, self.private_key)
                    cipher = Fernet(symmetric_key)
                    decrypted_data = cipher.decrypt(current.encrypted_data).decode()
                    if self.verify_signature(decrypted_data, current.signature, current.owner_public_key):
                        accessed_data.append(decrypted_data)
                        print(f"Data: {decrypted_data} - Signature verified, access granted")
                    else:
                        print(f"Data: {decrypted_data} - Signature verification failed")
                except:
                    print("Decryption failed")
            current = current.next
        return accessed_data
    
    def display(self):
        print(f"Linked List for User {self.user_name}:")
        current = self.head
        if not current:
            print("Empty list")
            return
        while current:
            owner_key = current.owner_public_key
            try:
                decrypted_data = self.cipher_suite.decrypt(current.encrypted_data).decode()
                is_valid = self.verify_signature(decrypted_data, current.signature, owner_key)
                validity = "Verified" if is_valid else "Invalid"
                print(f"Data: {decrypted_data} | Signature: {validity}")
            except:
                print("Could not decrypt data")
            current = current.next
        print()

A = LinkedList("A")
B = LinkedList("B")
C = LinkedList("C")

print("=== Adding data ===")
for data in [10, 20, 30]:
    A.add_node(data)
for data in [40, 50, 60]:
    B.add_node(data)
for data in [70, 80, 90]:
    C.add_node(data)

print("\n=== Displaying own lists ===")
A.display()
B.display()
C.display()

print("=== Granting access ===")
B.grant_access("A", A.public_key)
C.grant_access("A", A.public_key)

print("\n=== User A accessing others ===")
A.access_data(B, "A")
A.access_data(C, "A")

print("\n=== Unauthorized attempt ===")
B.access_data(C, "B")
