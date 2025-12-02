import json
from web3 import Web3, HTTPProvider

GANACHE_URL = "http://127.0.0.1:7545"
CONTRACT_ADDRESS = "0x70990A350E8662041E586bFaA5644c9ed7840cCc"

w3 = Web3(HTTPProvider(GANACHE_URL))
print("connected:", w3.is_connected())

with open("Report.json") as f:
    j = json.load(f)
metadata = json.loads(j["metadata"])
abi = metadata["output"]["abi"]

contract = w3.eth.contract(address=CONTRACT_ADDRESS, abi=abi)

print("Patients:")
print(contract.functions.getPatient().call())

print("\nHospitals:")
print(contract.functions.getHospital().call())
