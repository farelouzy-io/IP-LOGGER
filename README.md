FARELOUZY IP LOGGER

Lightweight IP Connection Logger — Python & Flask

FARELOUZY IP LOGGER is a lightweight web-based connection logging tool built with Python and Flask. It is designed for authorized network testing, web server experiments, and understanding how client connections appear to a server.

Features

- Client connection logging
- IP address detection
- Private and public IP classification
- Timestamp recording
- Browser User-Agent detection
- Automatic connection logging
- Localhost and LAN access
- Cloudflare Quick Tunnel compatibility
- Lightweight Flask web server
- Health-check endpoint

Requirements

- Python 3.10+
- pip
- Flask 3.x
- Internet connection for Cloudflare Tunnel

Project Structure

IP-LOGGER/
├── ip_logger.py
├── requirements.txt
├── visitors.log
└── .venv/

The log file is created according to the logging configuration in the source code.

Installation

1. Clone Repository

git clone https://github.com/farelouzy-io/IP-LOGGER.git
cd IP-LOGGER

2. Install Dependencies

Alpine Linux

apk update
apk add python3 py3-pip

Kali Linux / Debian / Ubuntu

sudo apt update
sudo apt install python3 python3-pip python3-venv

Termux

pkg update
pkg install python

3. Create Virtual Environment

python3 -m venv .venv

Activate it:

source .venv/bin/activate

4. Install Python Dependencies

pip install -r requirements.txt

Run Application

Start the Flask server:

python3 ip_logger.py

Default server port:

8080

Local access:

http://127.0.0.1:8080

LAN access:

http://YOUR-LAN-IP:8080

Cloudflare Tunnel

Cloudflare Quick Tunnel can expose the local Flask application through a temporary HTTPS address.

Install Cloudflared

For Alpine Linux ARM64, download the appropriate binary from the official Cloudflare releases.

Example:

curl -fL https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-arm64 -o cloudflared

Make it executable:

chmod +x cloudflared

Check installation:

./cloudflared --version

Start Tunnel

Keep the Flask server running in one terminal.

Open another terminal:

./cloudflared tunnel --url http://127.0.0.1:8080

Cloudflare will generate a temporary HTTPS URL.

Example format:

https://random-name.trycloudflare.com

The URL remains available while the tunnel process is running.

Health Check

Check whether the Flask application is responding:

curl -i http://127.0.0.1:8080/health

Expected response:

{
  "status": "online"
}

IP Address Information

The application can observe different connection addresses depending on the network configuration.

Address type| Description
Loopback| Local connection, such as 127.0.0.1
Private| Internal LAN address
Public| Globally routable IP address
Proxy| Address of an intermediary proxy or tunnel

When using Cloudflare Tunnel, Flask may see the local tunnel connection as its immediate remote address.

Cloudflare provides the "CF-Connecting-IP" HTTP header containing the visitor IP observed by Cloudflare. Only trust this header when requests are received through a verified Cloudflare connection.

IP geolocation is approximate and does not establish a person's exact physical location or identity.

Important Notes

- This project is intended for authorized testing and educational experiments.
- Inform visitors that connection metadata is being collected.
- Do not use the tool for covert tracking, harassment, or unauthorized identification.
- Protect log files because they may contain personal information.
- Cloudflare Quick Tunnel is intended for testing and does not guarantee production availability.
- Do not expose Flask's development server as a production service.

Technology Stack

- Python
- Flask
- Werkzeug
- Cloudflare Tunnel
- Linux / Alpine Linux

Compatibility

Environment| Compatibility
Alpine Linux| Supported
Kali Linux| Supported
Debian| Supported
Ubuntu| Supported
Termux| Supported, subject to environment compatibility
Android + Acode Terminal| Tested environment

Author

FARELOUZY

Exploring Technology, Research & Digital Innovation.

GitHub: https://github.com/farelouzy-io

---

© Farelouzy. All rights reserved.