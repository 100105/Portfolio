import os
import csv
import hashlib

folder_path = "/Users/sarashah/Desktop/university/Year 3/Networks and System Security/Portfolio/lab_4/files"
baseline_csv = "baseline.csv"

def hash_file(filepath):
    sha = hashlib.sha256()
    with open(filepath, "rb") as f:
        sha.update(f.read())
    return sha.hexdigest()

# baseline hashes added to dictionary
baseline = {}
with open(baseline_csv, "r") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        baseline[row["filename"]] = row["sha256_hash"]

print("\n Integrity Check :\n")

#tracks detections
modified = []
new_files = []
deleted_files = list(baseline.keys())

#checks folder
for filename in os.listdir(folder_path):
    full_path = os.path.join(folder_path, filename)
    if os.path.isfile(full_path):
        new_hash = hash_file(full_path)

        if filename not in baseline:
            new_files.append(filename)
        elif baseline[filename] != new_hash:
            modified.append(filename)
            deleted_files.remove(filename)
        else:
            deleted_files.remove(filename)

#tells findings
if not modified and not new_files and not deleted_files:
    print("Everything is safe (no changes found)\n")
else:
    if modified:
        print("files changed!!!")
        for f in modified:
            print("  -", f)

    if new_files:
        print("new files found:")
        for f in new_files:
            print("  -", f)

    if deleted_files:
        print("files missing/deleted:")
        for f in deleted_files:
            print("  -", f)
