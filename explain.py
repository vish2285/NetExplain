import json
import ollama

PORT_INFO = {
    "53": "DNS, turns website names into IP addresses. Normal on a router. Risk: low",
    "80": "HTTP, a web page with no encryption. On a router it's usually the admin login page. Risk: medium",
    "443": "HTTPS, an encrypted web page. On a router it's usually the admin login page. Risk: low",
    "88": "Kerberos, macOS uses it for sign-in and sharing between Apple devices. Risk: low",
    "5000": "On a Mac this is usually AirPlay Receiver, which lets other devices stream to it. Risk: low",
    "5900": "VNC screen sharing, lets someone see and control the screen. Risk: high if the password is weak",
    "49152": "Usually UPnP, which smart devices and routers use to find each other on the home network. Risk: medium",
}

with open('scan.json', 'r') as file:
    devices = json.load(file)

for device in devices:
    print(device)

    facts = []
    for port in device['ports']:
        portNumber = port.split('/')[0]
        fact = PORT_INFO.get(portNumber, "unknown")
        facts.append(f"Port {portNumber}: {fact}")

    question = f"""Device {device['ip']} {device['name']} has these open ports: {device['ports']}.
    Here are the facts about each port: {facts}
    Explain in simple terms what each port does and whether it is a risk on a home network, in 3 short sentences.
    Rules:
    - Only talk about the ports in the list.
    - Use only the facts given. Don't change the risk level.
    - If a port's fact says unknown, say 'not sure' instead of guessing.
    - If there are no open ports, say the device has nothing open and is low risk."""

    result = ollama.chat(model='llama3.2', messages=[{'role': 'user', 'content': question}])
    print(result["message"]["content"]) 
    device["explanation"] = result["message"]["content"]

with open("report.json", "w") as file:
    json.dump(devices, file, indent=2)

print("Saved report.json")