import requests
import os

url = "https://github.com/DIFACQUIM/Epi_food_Chemical_Database/raw/main/EpiFoodChemicalDatabase.csv"
output_path = "download/EpiFoodChemicalDatabase.csv"

def download_file(url, path):
    print(f"Downloading {url} to {path}...")
    response = requests.get(url, allow_redirects=True)
    if response.status_code == 200:
        with open(path, "wb") as f:
            f.write(response.content)
        print("Download complete.")
    else:
        raise Exception(f"Failed to download file. Status code: {response.status_code}")

if __name__ == "__main__":
    download_file(url, output_path)
