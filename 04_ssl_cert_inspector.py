import socket
import ssl

def inspect_ssl_certificate(domain_name):
    print(f"[+] Inspecting SSL/TLS Certificate & SANs for: {domain_name}\n" + "="*60)
    context = ssl.create_default_context()
    try:
        with socket.create_connection((domain_name, 443), timeout=10) as sock:
            with context.wrap_socket(sock, server_hostname=domain_name) as ssock:
                cert = ssock.getpeercert()
                issuer = dict(x[0] for x in cert.get('issuer', []))
                
                print(f"[1] CERTIFICATE ISSUER:")
                print(f"  ├─ Organization : {issuer.get('organizationName', 'N/A')}")
                print(f"  └─ Common Name   : {issuer.get('commonName', 'N/A')}")
                
                print(f"\n[2] VALIDITY DATES:")
                print(f"  ├─ Issued On     : {cert.get('notBefore')}")
                print(f"  └─ Expires On    : {cert.get('notAfter')}")
                
                sans = cert.get('subjectAltName', [])
                print(f"\n[3] ASSOCIATED DOMAINS IN SAME CERTIFICATE (SANs):")
                if sans:
                    for type_, alt_name in sans:
                        print(f"  ├─ Domain/Host : {alt_name}")
    except Exception as e:
        print(f"[-] SSL Inspection Error: {e}")

if __name__ == "__main__":
    inspect_ssl_certificate("dbuv6.com")