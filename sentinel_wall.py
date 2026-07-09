import os
import sys
import time
import subprocess
import psutil

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def get_system_metrics():
    """Fetches real-time hardware telemetry."""
    cpu = psutil.cpu_percent(interval=None)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    
    net_io = psutil.net_io_counters()
    sent_mb = net_io.bytes_sent / (1024 * 1024)
    recv_mb = net_io.bytes_recv / (1024 * 1024)
    
    return cpu, memory, disk, sent_mb, recv_mb

def get_active_connections():
    """Lists current active incoming connections on the server."""
    connections = []
    for conn in psutil.net_connections(kind='inet'):
        if conn.status == 'ESTABLISHED' and conn.raddr:
            connections.append(f"{conn.raddr.ip}:{conn.raddr.port} -> Local Port: {conn.laddr.port}")
    return connections[:5] # Limit to top 5 for UI clarity

def get_blocked_ips():
    """Reads current dropped/blocked IPs from iptables."""
    try:
        output = subprocess.check_output(["sudo", "iptables", "-L", "INPUT", "-v", "-n"], stderr=subprocess.DEVNULL).decode()
        blocked = []
        for line in output.split('\n'):
            if "DROP" in line and "0.0.0.0/0" not in line:
                parts = line.split()
                if len(parts) >= 8:
                    blocked.append(parts[7])
        return list(set(blocked))
    except Exception:
        return []

def block_ip(ip):
    """Executes rule to block a malicious IP address."""
    try:
        subprocess.run(["sudo", "iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"], check=True)
        print(f"[+] Successfully BLOCKED IP: {ip}")
    except Exception as e:
        print(f"[-] Failed to block IP: {e}")

def unblock_ip(ip):
    """Removes the rule blocking the specific IP."""
    try:
        subprocess.run(["sudo", "iptables", "-D", "INPUT", "-s", ip, "-j", "DROP"], check=True)
        print(f"[+] Successfully UNBLOCKED IP: {ip}")
    except Exception as e:
        print(f"[-] Failed to unblock IP: {e}")

def display_dashboard():
    cpu, mem, disk, sent, recv = get_system_metrics()
    connections = get_active_connections()
    blocked = get_blocked_ips()
    
    print("=" * 60)
    print("🛡️  SENTINEL WALL: SERVER MONITOR & FIREWALL MANAGER")
    print("=" * 60)
    
    print("\n📊 SYSTEM PERFORMANCE MONITOR")
    print(f"  [CPU Usage]    : [{'#' * int(cpu//5)}{'-' * (20 - int(cpu//5))}] {cpu}%")
    print(f"  [Memory Usage] : [{'#' * int(mem//5)}{'-' * (20 - int(mem//5))}] {mem}%")
    print(f"  [Disk Usage]   : [{'#' * int(disk//5)}{'-' * (20 - int(disk//5))}] {disk}%")
    print(f"  [Network I/O]  : Sent: {sent:.2f} MB | Received: {recv:.2f} MB")
    
    print("\n🌐 ACTIVE INBOUND CONNECTIONS (Top 5)")
    if connections:
        for conn in connections:
            print(f"  📍 {conn}")
    else:
        print("  No active external connections.")
        
    print("\n🚫 CURRENTLY BLOCKED IPs")
    if blocked:
        print(f"  {', '.join(blocked)}")
    else:
        print("  No restrictions active inside iptables rules.")
    
    print("\n" + "=" * 60)
    print("⚡ OPTIONS: [1] Block an IP  [2] Unblock an IP  [3] Refresh  [4] Exit")
    print("=" * 60)

def main():
    if os.geteuid() != 0:
        print("[-] Administrative Error: This manager requires sudo privileges to modify iptables firewall rules.")
        sys.exit(1)
        
    while True:
        clear_screen()
        display_dashboard()
        
        choice = input("\nChoose an option (Auto-refreshes on Enter): ").strip()
        
        if choice == '1':
            ip_to_block = input("Enter target IP address to DROP: ").strip()
            if ip_to_block:
                block_ip(ip_to_block)
                time.sleep(2)
        elif choice == '2':
            ip_to_unblock = input("Enter target IP address to ALLOW back: ").strip()
            if ip_to_unblock:
                unblock_ip(ip_to_unblock)
                time.sleep(2)
        elif choice == '3' or choice == '':
            continue
        elif choice == '4':
            print("\nExiting Sentinel Wall dashboard. Stay secure!")
            break
        else:
            print("Invalid input choice.")
            time.sleep(1)

if __name__ == "__main__":
    main()
