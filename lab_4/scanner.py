import os
import re

folder_path = "/Users/sarashah/Desktop/university/Year 3/Networks and System Security/Portfolio/lab_4/files"

SIGNATURES = [
    r"eval\(",
    r"base64\.b64decode",
    r"socket\.connect",
    r"exec\(",
    r"import os"
]

print("Scanning for patterns\n")

for filename in os.listdir(folder_path):
    full_path = os.path.join(folder_path, filename)
    if os.path.isfile(full_path):
        with open(full_path, "r", errors="ignore") as f:
            content = f.read()

        for signature in SIGNATURES:
            if re.search(signature, content):
                print(f"sus: {filename} contains pattern: {signature}")
