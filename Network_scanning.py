import socket
import threading

def get_hostname(ip):
    """Get hostname from IP address"""
    try:
        return socket.gethostbyaddr(ip)[0]
    except:
        return "Unknown"

def scan_device(ip):
    """Scan a single device using multiple ports"""
    common_ports = [22, 80, 443]  # SSH, HTTP, HTTPS
    
    for port in common_ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)  # Increased timeout
            result = sock.connect_ex((ip, port))
            sock.close()
            
            if result == 0:
                hostname = get_hostname(ip)
                print(f"Found: {ip}:{port} - {hostname}")
                return ip
        except:
            continue
    return None

def main():
    print("Simple Network Scanner")
    print("Scanning for active devices...")
    print("-" * 40)
    
    # First, find your actual network
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        print(f"Your IP: {local_ip}")
        network_base = ".".join(local_ip.split('.')[:-1]) + "."
        print(f"Scanning network: {network_base}1-254")
    except:
        network_base = "192.168.43."  # fallback to your original
        print(f"Using fallback network: {network_base}1-254")
    
    found_devices = []
    threads = []
    
    def scan_and_append(ip):
        result = scan_device(ip)
        if result:
            found_devices.append(result)
    
    for i in range(1, 255):
        ip = network_base + str(i)
        thread = threading.Thread(target=scan_and_append, args=(ip,))
        thread.start()
        threads.append(thread)
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    print("-" * 40)
    print(f"Scan complete! Found {len(found_devices)} devices")
    if found_devices:
        print("Found devices:", found_devices)

if __name__ == "__main__":
    main()
