# ⚡NetExplain⚡

![Report Page](/screenshots/report.png)

* NetExplain scans my home Wi-Fi network, finds every device on it, and checks which ports are open.
* Then it uses an AI model running on my own laptop to explain each port in plain English and rate the risk as low, medium or high.
* At the end it builds a simple web page with the full report, so I can see everything on my network in one place.
* Everything runs locally. None of the scan data gets sent to the internet.


# Why I Built It
The first time I ran nmap I got a bunch of numbers like 49152/tcp and 5900/tcp and had no idea what they meant. I wanted a tool that tells me what is on my network and if I should worry about it.


# How It Works
1. `my_scan.py` runs nmap to find the devices, then scans each one for open ports and saves it to `scan.json`.
2. `explain.py` sends each device's ports to llama3.2 through Ollama, along with a list of facts about each port, and saves the answers to `report.json`.
3. `make_page.py` turns `report.json` into `report.html`.


# Built With
[![Made with](https://skillicons.dev/icons?i=py,html,css,git,github)](https://skillicons.dev)

# Tools
![nmap](https://img.shields.io/badge/nmap-0E83CD?style=for-the-badge&logo=gnubash&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white)
![llama3.2](https://img.shields.io/badge/llama3.2-0467DF?style=for-the-badge&logo=meta&logoColor=white)

# Libraries
![subprocess](https://img.shields.io/badge/subprocess-3776AB?style=for-the-badge&logo=python&logoColor=white)
![json](https://img.shields.io/badge/json-000000?style=for-the-badge&logo=json&logoColor=white)
![ollama](https://img.shields.io/badge/ollama-3776AB?style=for-the-badge&logo=python&logoColor=white)
![html](https://img.shields.io/badge/html-3776AB?style=for-the-badge&logo=python&logoColor=white)


# What I Learned
* Small AI models guess a lot. At first it called port 5900 RDP when it is really VNC, and it gave two different risk levels for the same port. I fixed it by giving the model a short list of facts about each port, so now it explains the facts instead of guessing.
* Using html.escape so nothing on the page can run as code, which blocks XSS.


# How To Run It
```
brew install nmap ollama
brew services start ollama
ollama pull llama3.2
pip3 install ollama
```

Change `NETWORK` in `my_scan.py` to your own network, then run:

```
sudo python3 my_scan.py
python3 explain.py
python3 make_page.py
open report.html
```

* Only scan networks you own or have permission to scan.
