import json 
import ollama 

with open('scan.json' , 'r') as file:
    devices = json.load(file)

for device in devices:
    print(device)
    question = f"Device {device['ip']} {device['name']} has these open ports: {device['ports']}. ... explain in simple terms what each port does and whether each port is a risk on a home network, respond in 3 short sentences"

    result = ollama.chat(model='llama3.2', messages=[{'role': 'user', 'content': question}] )

    print(result["message"]["content"])