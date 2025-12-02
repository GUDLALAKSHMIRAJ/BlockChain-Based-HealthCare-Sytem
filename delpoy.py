import json
from web3 import Web3

# Connect Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))
print("Connected:", w3.is_connected())

# Load file
with open("Report.json") as f:
    data = json.load(f)

# metadata is a STRING → must decode again
metadata = json.loads(data["metadata"])

abi = metadata["output"]["abi"]
bytecode = data["bytecode"]["object"]

account = w3.eth.accounts[0]
print("Using account:", account)

# Build contract
Report = w3.eth.contract(abi=abi, bytecode=bytecode)

# Deploy
tx_hash = Report.constructor().transact({
    "from": account,
    "gas": 3000000
})

tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("Contract deployed at:", tx_receipt.contractAddress)
