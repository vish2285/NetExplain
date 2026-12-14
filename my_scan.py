import subprocess

NETWORK = "10.0.0.0/24" #0-256 subnet all devices 


result = subprocess.run(["nmap", "-sn" , NETWORK], capture_output = True, text = True )

lines = result.stdout.splitlines()

for line in lines:
    if line.startswith("Nmap scan report for"):
        result= line.split()[-1]
        print(result)


