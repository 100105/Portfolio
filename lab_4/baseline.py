import os
import hashlib
import csv
from datetime import datetime

folder_path = "/Users/sarashah/Desktop/university/Year 3/Networks and System Security/Portfolio/lab_4/section 1/files"
output_csv = "baseline.csv"

def hash_file(filepath):
    sha = hashlib.sha256()
    with open(filepath, "rb") as f:
        sha.update(f.read())
    return sha.hexdigest()

print("Current working directory:", os.getcwd())
print("Folder path being checked:", folder_path)
print("Files detected inside folder:", os.listdir(folder_path))

# makes csv
with open(output_csv, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["filename", "sha256_hash", "timestamp"])

    for filename in os.listdir(folder_path):
        full_path = os.path.join(folder_path, filename)
        if os.path.isfile(full_path):
            file_hash = hash_file(full_path)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            writer.writerow([filename, file_hash, timestamp])
            print(f"Hashed: {filename}")

print("\nBaseline created  → baseline.csv")
