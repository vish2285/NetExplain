import subprocess

NETWORK = "10.0.0.0/24" #0-256 subnet all devices 


result = subprocess.run(["nmap", "-sn" , NETWORK], capture_output = True, text = True )

lines = result.stdout.splitlines()

listIP = []
for line in lines:
    if line.startswith("Nmap scan report for"):
        listIP.append(line.split()[-1])

for i in listIP:
    print(i)

print(f"Found {len(listIP)} devices")

