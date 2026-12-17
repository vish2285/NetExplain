import json 

with open('scan.json' , 'r') as file:
    devices = json.load(file)

for device in devices:
    print(device)