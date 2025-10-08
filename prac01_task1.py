import rsa
from cryptography.fernet import Fernet

class Node:
    def __init__(self, encrypted_data, signature, owner_public_key, encrypted_keys):
        self.encrypted_data = encrypted_data
        self.signature = signature
        self.owner_public_key = owner_public_key
        self.encrypted_keys = encrypted_keys
        self.next = None

class LinkedList:
    def __init__(self, user_name, signature):
        self.head = None
        self.user_name = user_name
        self.id_signature = signature
        (pub, priv) = rsa.newkeys(2048)
        self.public_key = pub
        self.private_key = priv
        self.symmetric_key = Fernet.generate_key()
        self.fernet = Fernet(self.symmetric_key)

    def verify_signature(self, signature):
        return self.id_signature == signature

    def add_node(self, data, signature):
        if not self.verify_signature(signature):
            print(f"Invalid signature for User {self.user_name}. Data not added.")
            return False
        data_bytes = str(data).encode()
        sig = rsa.sign(data_bytes, self.private_key, 'SHA-256')
        encrypted_data = self.fernet.encrypt(data_bytes)
        encrypted_keys = {self.user_name: rsa.encrypt(self.symmetric_key, self.public_key)}
        new_node = Node(encrypted_data, sig, self.public_key, encrypted_keys)
        if not self.head:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node
        print(f"Data {data} added to User {self.user_name}'s list.")
        return True

    def grant_access(self, grantee_name, grantee_public_key):
        cur = self.head
        while cur:
            cur.encrypted_keys[grantee_name] = rsa.encrypt(self.symmetric_key, grantee_public_key)
            cur = cur.next
        print(f"User {self.user_name} granted access to {grantee_name}.")

    def access_data(self, target_user, requester_name):
        print(f"User {self.user_name} attempting to access {target_user.user_name}'s data as {requester_name}:")
        cur = target_user.head
        while cur:
            if requester_name not in cur.encrypted_keys:
                print("  Access denied for this node (no encrypted symmetric key for requester).")
            else:
                try:
                    enc_sym = cur.encrypted_keys[requester_name]
                    sym_key = rsa.decrypt(enc_sym, self.private_key)
                    dec = Fernet(sym_key).decrypt(cur.encrypted_data).decode()
                    try:
                        rsa.verify(dec.encode(), cur.signature, cur.owner_public_key)
                        print(f"  Data: {dec} | Signature: Verified")
                    except rsa.VerificationError:
                        print(f"  Data: {dec} | Signature: Invalid")
                except Exception:
                    print("  Decryption failed for this node.")
            cur = cur.next

    def display(self):
        print(f"Linked List for User {self.user_name}:")
        cur = self.head
        while cur:
            try:
                dec = self.fernet.decrypt(cur.encrypted_data).decode()
                try:
                    rsa.verify(dec.encode(), cur.signature, cur.owner_public_key)
                    print(f"  Data: {dec} | Signature: Verified")
                except rsa.VerificationError:
                    print(f"  Data: {dec} | Signature: Invalid")
            except Exception:
                print("  Could not decrypt node.")
            cur = cur.next
        print()

# Example usage with consistent signatures
A = LinkedList("A", "sigA123")
B = LinkedList("B", "sigB456")
C = LinkedList("C", "sigC789")

A.add_node(10, "sigA123")
A.add_node(20, "sigA123")
A.add_node(30, "sigA123")

B.add_node(40, "sigB456")
B.add_node(50, "sigB456")
B.add_node(60, "sigB456")

C.add_node(70, "sigC789")
C.add_node(80, "sigC789")
C.add_node(90, "sigC789")

A.add_node(100, "wrongSig")

print()
A.display()
B.display()
C.display()

B.grant_access("A", A.public_key)
C.grant_access("A", A.public_key)

print()
A.access_data(B, "A")
print()
A.access_data(C, "A")
print()
B.access_data(C, "B")
