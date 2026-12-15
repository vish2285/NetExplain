import subprocess

NETWORK = "10.0.0.0/24" #0-256 subnet all devices 


result = subprocess.run(["nmap", "-sn" , NETWORK], capture_output = True, text = True )

lines = result.stdout.splitlines()

listIP = []
for line in lines:
    if line.startswith("Nmap scan report for"):
        listIP.append(line.split()[-1])

print(f"Found {len(listIP)} devices")

for ip in listIP:
    print(ip)
    count = 0
    result = subprocess.run(['nmap','-F', ip], capture_output=True, text= True)
    listOfLine= result.stdout.splitlines()
    for line in listOfLine:
        if "open" in line:
            count+=1
            print(line)

    if count == 0:
        print("no open ports")
    


