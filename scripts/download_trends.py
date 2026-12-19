# Download all #Secim2023 trend files listed in data/trend_files.csv
import csv
import os
import urllib.request

LIST_FILE = "data/trend_files.csv"
OUT_DIR = "data/raw"
BASE_URL = "https://dataverse.harvard.edu/api/access/datafile/"

os.makedirs(OUT_DIR, exist_ok=True)

with open(LIST_FILE, encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

for i, row in enumerate(rows, start=1):
    path = os.path.join(OUT_DIR, row["filename"])
    if os.path.exists(path) and os.path.getsize(path) == int(row["size_bytes"]):
        print(f"[{i}/{len(rows)}] already downloaded: {row['filename']}")
        continue
    request = urllib.request.Request(
        BASE_URL + row["file_id"],
        headers={"User-Agent": "rubble-to-ballot DSA210 student project"},
    )
    with urllib.request.urlopen(request) as response, open(path, "wb") as out:
        out.write(response.read())
    print(f"[{i}/{len(rows)}] downloaded: {row['filename']}")

print("Done.")