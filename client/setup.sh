#!/bin/bash
sudo apt update
sudo apt install python3-pip -y
sudo pip3 install -r requirements.txt

sudo cp session_client.py /usr/local/bin/session_client.py

echo "[Unit]
Description=Session Client Service
After=network.target

[Service]
ExecStart=/usr/bin/python3 /usr/local/bin/session_client.py
Restart=always
User=root

[Install]
WantedBy=multi-user.target" | sudo tee /etc/systemd/system/session_client.service

sudo systemctl daemon-reload
sudo systemctl enable session_client
sudo systemctl start session_client

echo '✅ Session Client Installed and Running'
