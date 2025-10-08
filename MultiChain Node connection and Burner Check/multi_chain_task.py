# -*- coding: utf-8 -*-
"""
Created on Tue Oct  7 10:25:48 2025

@author: shaheer
"""

import hashlib
import multichain
import json
rpcuser = "multichainrpc"
rpcpassword = "DY18sp4rpV8yYKT1Wo5BLiBW4sykUR7gNNydLrdgT5Ko"
rpchost = "127.0.0.1"
rpcport = "9564"
chainname = "ShaheerYar"
mc =multichain.MultiChainClient(rpchost, rpcport, rpcuser, rpcpassword)
server_address = mc.getaddresses()
result = mc.getinfo()
print(result)
print(server_address) 
