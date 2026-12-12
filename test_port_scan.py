import socket, time, random

TARGET = "10.86.175.140"
ports = random.sample(range(10000, 60000), 30)

print(f"Scanning {TARGET} - FAST scan, 30 ports in ~3 sec, 1 window")
print(f"Ports: {ports}")

for port in ports:
    try:
        s = socket.socket()
        s.settimeout(0.2)
        s.connect((TARGET, port))
        s.close()
    except:
        pass
    print(f"Port {port} - checked")

print("Done! Check main.py - should say ALERT")