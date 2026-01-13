# IDOR Parameter Fuzzer 

A Python-based security testing tool to identify **Insecure Direct Object Reference (IDOR)**
vulnerabilities by fuzzing object ID parameters and comparing server responses.

This tool is designed for **web application and API penetration testing**.

---

## 🚀 Features
- Fuzzes numeric/object ID parameters
- Uses authenticated session (Cookie-based)
- Detects potential IDOR via response length comparison
- Simple CLI-based usage
- Lightweight and easy to modify

---

## 🧠 How It Works
1. Sends authenticated requests with different object IDs
2. Records the baseline response
3. Flags cases where:
   - HTTP status is `200`
   - Response length differs from baseline
---


