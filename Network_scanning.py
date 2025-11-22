import socket
import threading

def get_hostname(ip):
    """Get hostname from IP address"""
    try:
        return socket.gethostbyaddr(ip)[0]
    except:
        return "Unknown"

def scan_device(ip):
    """Scan a single device using ping"""
    try:
        # Try to connect to common port (22 - SSH)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((ip, 22))
        sock.close()
        
        if result == 0:
            hostname = get_hostname(ip)
            print(f"Found: {ip} - {hostname}")
            return ip
    except:
        pass
    return None

def main():
    print("Simple Network Scanner")
    print("Scanning for active devices...")
    print("-" * 40)
    
    # Scan common local network range
    base_ip = "192.168.1."
    found_devices = []
    threads = []
    
    for i in range(1, 255):
        ip = base_ip + str(i)
        thread = threading.Thread(target=lambda: scan_device(ip) and found_devices.append(ip))
        thread.start()
        threads.append(thread)
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    print("-" * 40)
    print(f"Scan complete! Found {len(found_devices)} devices")

if __name__ == "__main__":
    main()