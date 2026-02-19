# Payload Generation & Evasion Tool 🛠️

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Kali%20Linux%2C%20Windows-lightgrey)
![License](https://img.shields.io/badge/License-Educational%20Use-red)
![Build](https://img.shields.io/badge/Build-Passing-brightgreen)
![GitHub Repo](https://img.shields.io/badge/GitHub-Repo-blue?logo=github)

A **modular security testing tool** to generate **evasion-ready payloads** for XSS, SQL Injection, and Command Injection.  
Ideal for penetration testing practice, research, and learning input validation bypass techniques.

---

## 🌟 Features

### **1️⃣ XSS Payload Generator**
- Reflected, Stored, DOM-based XSS  
- Bypass techniques: SVG, `srcdoc`, JS events (`onerror`, `onclick`), null-byte injections  
- Payload obfuscation & encoding (Base64, URL, Hex, Unicode)

### **2️⃣ SQL Injection Payload Generator**
- Error-based, Union-based, Blind SQLi  
- WAF evasion: comments, case manipulation, special characters  
- Keyword splitting (e.g., `UN/**/ION`)

### **3️⃣ Command Injection Payload Generator**
- Linux commands: `; whoami`, `&& id`, `| uname -a`  
- Windows commands: `&& whoami`, `& net user`, `| dir`  
- Bypass via command chaining and encoding tricks

### **4️⃣ Encoding & Obfuscation**
- Base64, URL, Hex, Unicode  
- Random spacing, comments, case variation

### **5️⃣ Output Options**
- CLI output  
- JSON export  
- Clipboard copy

---

## ⚡ Usage (CLI)

```bash
# Generate XSS payload
python payload-tool.py --xss

# Generate Union-based SQLi with WAF bypass
python payload-tool.py --sqli --type=union --bypass

# Generate Linux command injection payload encoded in Base64
python payload-tool.py --cmd --os=linux --encode=base64

# Export payload list to JSON
python payload-tool.py --export=payloads.json
```

---

## 📂 Project Structure

```
payload-gen/
│
├── modules/
│   ├── xss.py
│   ├── sqli.py
│   └── cmd_injection.py
│
├── utils/
│   ├── encoding.py
│   └── obfuscation.py
│
├── src/
├── payload-tool.py
├── requirements.txt
└── README.md
```

---

## 🖥 Optional GUI (Bonus)
Launch GUI (Tkinter or Flask):

```bash
python gui.py
```

---

## ⚠️ Disclaimer

**For educational purposes only.**  
Do not use on unauthorized systems. Always obtain permission before testing.

---

## 📸 Demo / Screenshots

*(Insert screenshots or demo GIFs of XSS, SQLi, and Command Injection payloads)*

---

## 📝 Author

**Bilal Rajpoot**  
Security Research Intern – Payload Generation & Evasion Tool (2025)
