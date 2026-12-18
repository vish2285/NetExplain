import json
import html

with open("report.json", "r") as file:
    devices = json.load(file)

page = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>NetExplain report</title>
<style>
  body { font-family: -apple-system, sans-serif; max-width: 800px; margin: 40px auto; padding: 0 20px; }
  .device { border: 1px solid #ccc; border-radius: 8px; padding: 16px; margin-bottom: 16px; }
  .ports { color: #555; font-family: monospace; }
  .explanation { white-space: pre-wrap; }
</style>
</head>
<body>
<h1>NetExplain report</h1>
"""

for device in devices:
    name = device["name"] or "(no name)"
    if device["ports"]:
        ports = ", ".join(port.split()[0] for port in device["ports"])
    else:
        ports = "no open ports"
    explanation = device.get("explanation", "")

    page += f"""<div class="device">
<h2>{html.escape(device['ip'])} {html.escape(name)}</h2>
<p class="ports">{html.escape(ports)}</p>
<p class="explanation">{html.escape(explanation)}</p>
</div>
"""

page += "</body>\n</html>\n"

with open("report.html", "w") as file:
    file.write(page)

print("Saved report.html")