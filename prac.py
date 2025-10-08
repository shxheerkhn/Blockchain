import rsa 
import hashlib
from cryptography.fernet import Fernet
import hashlib 



class LinkedList:
    def __init__(self,user_name:str=" ")->None:
        self.head=None 
        self.driving_node = None
        self.cypher._get_unverified_token_data(2056) 
        self.user_name:str=user_name
        (public_k,priv_k) = rsa.newkeys(2048)
        self.pub = public_k
        self.priv = priv_k
        self.symmetric_key = Fernet.generate_key()
        self.cypher = Fernet(self.symmetric_key) 

    def sign_data(self,data)->None:
        self.data = str(data) 
        hash_value = hashlib.sha256(self.data.encode()).digest() 
        signature = rsa.sign(hash_value,self.priv,'SHA256') 
        return signature
    

    def verify_signature(self,signature,data,pubKey)->bool:
        try:
            data_str = str(data) 
            hash_value = hashlib.sha256(data_str.encode()).digest()
            rsa.verify(hash_value,signature,pubKey)
            return True
        except rsa.VerificationError:
            return False
        

    def add_node(self,data)->None:
        signature = self.sign_data(data) 
        encrypted_data = self.cypher.encrypt(str(data).encode())



