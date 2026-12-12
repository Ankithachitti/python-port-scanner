import socket
import datetime

# 1. Define the Target: Your Own Router's IP
TARGET_IP = "192.168.1.1"
START_PORT = 20
END_PORT = 100

print(f"Starting Scan on {TARGET_IP}...")
print(f"Time: {datetime.datetime.now()}")

try:
    # 2. Loop through all Ports
    for port in range(START_PORT, END_PORT + 1):
        # Create a socket object
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Set a timeout (0.5 seconds)
        socket.setdefaulttimeout(0.5)

        # 3. Try to connect
        # The result returns 0 if the port is OPEN
        result = s.connect_ex((TARGET_IP, port))
        if result == 0:
            print(f"[+] Port {port} is OPEN")

        s.close()

except KeyboardInterrupt:
    print("Scan Stopped by User.")
except socket.error:
    print("Could not connect to server.")

print("Scan Completed")