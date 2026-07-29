# 🛡️ Deep-Dive Threat Intelligence Investigation: Task-Scam Ecosystem (SHEIN Impersonation)

![Threat Intel](https://img.shields.io/badge/Domain-Threat%20Intelligence-red)
![Role](https://img.shields.io/badge/Role-SOC%20Analyst%20%2F%20Threat%20Hunter-blue)
![Python](https://img.shields.io/badge/Language-Python%203-green)

## 📌 Executive Summary
This project presents a hands-on Threat Intelligence investigation into an active social engineering and phishing campaign impersonating the global retail brand **SHEIN** in Morocco. 

The threat actors utilized URL shortener obfuscation, dynamic Single Page Application (SPA) frontends, and Cloudflare reverse proxy infrastructure to execute a "Task Scam" (Pig Butchering / 杀猪盘) scheme designed to harvest user PII, bank account details, and unauthorized deposit payments.

---

## 🎯 Indicators of Compromise (IOCs) Matrix

| Attribute | Value | Context / Threat Analysis |
| :--- | :--- | :--- |
| **Initial Short Link** | `https://bit.ly/register066` | Obfuscated vector delivered via chat apps. |
| **Shortener Hop IP** | `67.199.248.10` | Bitly redirection infrastructure. |
| **Final Target URL** | `https://dbuv6.com/?invite_code=JRNWN` | Unauthorized SPA portal mimicking SHEIN. |
| **Target Threat Domain**| `dbuv6.com` | Newly registered scam domain. |
| **Reverse Proxy IP** | `104.21.25.251` | Cloudflare Proxy (Hiding origin host). |
| **Affiliate Tracking Code**| `invite_code=JRNWN` | Recruiter ID for task-scam commissions. |
| **SSL Issuer** | Google Trust Services (`WE1`) | Issued: Jun 23, 2026 – Expires: Sep 21, 2026. |
| **SSL SANs** | `dbuv6.com`, `*.dbuv6.com` | Wildcard certificate covering hidden subdomains. |

---

## 🔬 Reverse Engineering & Static JS Analysis Findings

Static inspection of client-side JavaScript bundles (`/static/js/app.ebd7fb3a.js`) revealed **65 hidden RESTful API endpoints**:

* **Financial & Deposit Harvesting:**
  * `/recharge/pay`, `/recharge/info`
  * `/withdrawal/create`, `/withdrawal/revoke` (Logic for blocking withdrawals)
* **PII Exfiltration:**
  * `/bankinfo/retrieve`, `/bank/retrieve`, `/setting/bind`
* **Task Engine Operations:**
  * `/work/task`, `/merchant/sign`
* **Attribution Artifacts:**
  * Discovered internal Chinese language strings (`新增/修改` - *Add/Modify*) inside JS comments, linking the source code to Asian Commercial Crime Syndicates (Scam-as-a-Service kit).

---

## 🛠️ Python Forensics Toolset

* `01_link_redirect_tracer.py`: Uncovers HTTP 301/302 redirection paths and resolves node IPs.
* `02_advanced_threat_analyzer.py`: Inspects DOM trees and detects client-side SPA architectures.
* `03_js_endpoint_miner.py`: Mines JavaScript bundles via Regex to unmask hidden API endpoints.
* `04_ssl_cert_inspector.py`: Queries SSL/TLS certificates and extracts Subject Alternative Names (SANs).

---

## 🗺️ MITRE ATT&CK Mapping

* **Reconnaissance (`T1598.003`):** Impersonation of trusted brand (SHEIN).
* **Resource Development (`T1583.001`):** Domain registration (`dbuv6.com`) under wildcard SSL.
* **Initial Access (`T1566.002`):** Shortened link delivery via chat messaging.
* **Execution (`T1204.001`):** Social engineering forcing immediate user registration.
* **Credential Access (`T1056`):** API collection of banking credentials and user PII.

---
*Notice: Published strictly for educational purposes, defensive security research, and Threat Intelligence documentation.*