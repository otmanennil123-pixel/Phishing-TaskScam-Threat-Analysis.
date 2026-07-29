import requests
import re
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup

def mine_js_and_endpoints(target_url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) ThreatIntelAnalyzer/3.0'
    }
    print(f"[+] Launching Deep JS & Endpoint Mining for: {target_url}\n" + "="*60)
    
    try:
        response = requests.get(target_url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        script_tags = soup.find_all('script')
        js_urls = []
        
        for script in script_tags:
            src = script.get('src')
            if src:
                js_urls.append(urljoin(target_url, src))
        
        url_pattern = re.compile(r'(?:"|\')((?:https?://|/|../)[^"\'>\s]+)(?:"|\')')
        api_pattern = re.compile(r'(?:"|\')(/api/v\d?/[^"\'>\s]+|/user/[^"\'>\s]+|/auth/[^"\'>\s]+)(?:"|\')')
        
        extracted_endpoints = set()
        for js_url in js_urls:
            try:
                js_resp = requests.get(js_url, headers=headers, timeout=8)
                if js_resp.status_code == 200:
                    matches = url_pattern.findall(js_resp.text)
                    api_matches = api_pattern.findall(js_resp.text)
                    for match in set(matches + api_matches):
                        if len(match) > 3 and not match.endswith(('.png', '.jpg', '.css', '.svg', '.vue')):
                            extracted_endpoints.add((js_url, match))
            except Exception:
                pass
                
        if extracted_endpoints:
            print(f"[✔] EXTRACTED HIDDEN ENDPOINTS ({len(extracted_endpoints)} discovered):")
            for source_js, endpoint in list(extracted_endpoints)[:25]:
                print(f"  ├─ Endpoint: {endpoint:<35} | Source: {urlparse(source_js).path}")

    except Exception as e:
        print(f"[-] Error: {e}")

if __name__ == "__main__":
    target = "https://dbuv6.com/?invite_code=JRNWN"
    mine_js_and_endpoints(target)