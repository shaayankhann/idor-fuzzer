import requests
import sys

# ==============================
# USAGE CHECK
# ==============================
if len(sys.argv) != 4:
    print("Usage: python idor_fuzzer.py <url> <param_name> <cookie>")
    print("Example:")
    print('python idor_fuzzer.py "http://target.com/profile" "user_id" "session=abcd1234"')
    sys.exit(1)

url = sys.argv[1]
param_name = sys.argv[2]
cookie_value = sys.argv[3]

headers = {
    "User-Agent": "IDOR-Fuzzer",
    "Cookie": cookie_value
}

timeout = 5

# ==============================
# READ IDS
# ==============================
with open("ids.txt", "r") as f:
    ids = f.readlines()

print("\n[*] Starting IDOR fuzzing...\n")

baseline_response = None

# ==============================
# FUZZING LOGIC
# ==============================
for id_value in ids:
    id_value = id_value.strip()

    params = {
        param_name: id_value
    }

    try:
        response = requests.get(url, headers=headers, params=params, timeout=timeout)

        content_length = len(response.text)
        status_code = response.status_code

        print(f"[+] Testing {param_name}={id_value} | Status: {status_code} | Length: {content_length}")

        # First response as baseline
        if baseline_response is None:
            baseline_response = content_length
            continue

        # Possible IDOR detection
        if status_code == 200 and content_length != baseline_response:
            print("    🔥 POSSIBLE IDOR FOUND!")
            print(f"    ➜ ID value: {id_value}")
            print(f"    ➜ Response length changed: {baseline_response} -> {content_length}\n")

    except requests.exceptions.RequestException:
        print(f"[!] Error testing {param_name}={id_value}")

print("\n[*] IDOR fuzzing completed.")
