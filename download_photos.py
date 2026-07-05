import os
import re
import requests
import pandas as pd

# ====== SETTINGS ======
excel_file = "UPLOAD YOUR  PASSPORT SIZE PHOTO.xlsx"
sheet_name = "Form Responses 1"

name_column = "NAME"
branch_column = "BRANCH"
link_column = "UPLOAD YOUR PHOTO "

output_folder = "Downloaded_Photos"
# ======================

os.makedirs(output_folder, exist_ok=True)

df = pd.read_excel(excel_file, sheet_name=sheet_name)

def extract_file_id(url):
    if pd.isna(url):
        return None

    url = str(url)

    patterns = [
        r'/d/([A-Za-z0-9_-]+)',
        r'id=([A-Za-z0-9_-]+)'
    ]

    for p in patterns:
        m = re.search(p, url)
        if m:
            return m.group(1)

    return None

for i, row in df.iterrows():

    name = str(row[name_column]).strip()
    branch = str(row[branch_column]).strip()
    link = str(row[link_column]).strip()

    file_id = extract_file_id(link)

    if not file_id:
        print(f"Skipping row {i+2}: Invalid link")
        continue

    download_url = f"https://drive.google.com/uc?export=download&id={file_id}"

    filename = f"{name}_{branch}.jpg"
    filename = re.sub(r'[\\/:*?"<>|]', "_", filename)

    save_path = os.path.join(output_folder, filename)

    try:
        response = requests.get(download_url)

        if response.status_code == 200:
            with open(save_path, "wb") as f:
                f.write(response.content)
            print(f"✓ Downloaded {filename}")
        else:
            print(f"✗ Failed {filename}")

    except Exception as e:
        print(e)

print("\nDone!")