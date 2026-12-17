import subprocess
import json

NETWORK = "10.0.0.0/24" #0-256 subnet all devices 


result = subprocess.run(["nmap", "-sn" , NETWORK], capture_output = True, text = True )

lines = result.stdout.splitlines()

listIP = []
for line in lines:
    if line.startswith("Nmap scan report for"):
        listIP.append(line.split()[-1])

print(f"Found {len(listIP)} devices")

devices= []
for ip in listIP:
    result = subprocess.run(['nmap', '-F', ip], capture_output=True, text=True)
    listOfLine = result.stdout.splitlines()

    name = ''
    ports = []                      # 1. empty list for this device's ports

    for line in listOfLine:
        if line.startswith('MAC') and "(" in line:
            name = line[line.find("("):]
        if "open" in line:
            ports.append(line)      # 2. save instead of print

    print(ip, name)                 # 3. after the loop: IP first
    for port in ports:
        print("   ", port)
    if len(ports) == 0:
        print("    no open ports")

    hashmap = {}
    hashmap["ip"] = ip
    hashmap["name"] = name
    hashmap['ports'] = ports

    devices.append(hashmap)

print(devices)

with open ("scan.json", 'w') as file:
    json.dump(devices, file, indent=2)
