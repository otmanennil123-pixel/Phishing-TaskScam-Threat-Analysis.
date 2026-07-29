import requests
import socket
from urllib.parse import urlparse
from bs4 import BeautifulSoup

def analyze_phishing_landing_page(target_url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) ThreatIntelAnalyzer/2.0'
    }
    print(f"[+] Starting DOM & Form Structure Analysis: {target_url}\n" + "="*60)
    
    try:
        response = requests.get(target_url, headers=headers, timeout=12, allow_redirects=True)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        page_title = soup.title.string.strip() if soup.title and soup.title.string else "No Title Found"
        forms = soup.find_all('form')
        
        print(f"  ├─ Page Title   : {page_title}")
        print(f"  └─ HTML Forms   : Detected {len(forms)} form(s)")
        
        if forms:
            for f_idx, form in enumerate(forms, start=1):
                action = form.get('action', 'N/A')
                method = form.get('method', 'GET').upper()
                print(f"\n      --- Form #{f_idx} [Method: {method} | Action: {action}] ---")
                
                inputs = form.find_all(['input', 'select', 'textarea'])
                for inp in inputs:
                    i_type = inp.get('type', 'text')
                    i_name = inp.get('name', 'N/A')
                    i_placeholder = inp.get('placeholder', 'N/A')
                    print(f"      [Input] Type: {i_type:<10} | Name: {i_name:<15} | Placeholder: {i_placeholder}")
        else:
            print("  [!] Notice: No standard HTML forms detected directly in static DOM.")
            print("      Page loads interface dynamically via Client-Side JavaScript (Single Page Application - SPA).")

    except requests.exceptions.RequestException as e:
        print(f"[-] Execution Error: {e}")

if __name__ == "__main__":
    target = "https://bit.ly/register066"
    analyze_phishing_landing_page(target)