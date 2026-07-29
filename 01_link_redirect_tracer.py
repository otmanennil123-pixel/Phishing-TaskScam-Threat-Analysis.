import requests
import socket
from urllib.parse import urlparse

def analyze_redirection(target_url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) ThreatIntelAnalyzer/1.0'
    }
    print(f"[+] Starting Redirection Chain Analysis for: {target_url}\n" + "="*60)
    
    try:
        response = requests.get(target_url, headers=headers, timeout=10, allow_redirects=True)
        if response.history:
            for index, resp in enumerate(response.history, start=1):
                domain = urlparse(resp.url).netloc
                try:
                    ip_address = socket.gethostbyname(domain)
                except socket.gaierror:
                    ip_address = "IP Resolution Failed"
                    
                print(f"Hop {index}: [{resp.status_code}] {resp.url}")
                print(f"  ├─ Domain    : {domain}")
                print(f"  └─ Server IP : {ip_address}\n")
        else:
            print("[!] No redirects detected. Direct link.")

        final_domain = urlparse(response.url).netloc
        try:
            final_ip = socket.gethostbyname(final_domain)
        except socket.gaierror:
            final_ip = "IP Resolution Failed"

        print("="*60)
        print(f"[✔] FINAL LANDING PAGE:")
        print(f"  ├─ Final URL   : {response.url}")
        print(f"  ├─ Final Domain: {final_domain}")
        print(f"  ├─ Final IP    : {final_ip}")
        print(f"  └─ Web Server  : {response.headers.get('Server', 'Unknown')}")

    except requests.exceptions.RequestException as e:
        print(f"[-] Error executing request: {e}")

if __name__ == "__main__":
    url_to_test = "https://bit.ly/register066"
    analyze_redirection(url_to_test)