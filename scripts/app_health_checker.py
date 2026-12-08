import requests
from datetime import datetime

URLS = [
    "https://google.com",
    "https://github.com",
    "https://hub.docker.com"
]

def check_application(url):
    try:
        response = requests.get(url, timeout=5)

        if response.status_code < 400:
            print(f"[UP] {url} - Status: {response.status_code}")
        else:
            print(f"[DOWN] {url} - Status: {response.status_code}")

    except requests.RequestException as error:
        print(f"[DOWN] {url} - {error}")

if __name__ == "__main__":
    print(f"Application Health Report - {datetime.now()}")

    for url in URLS:
        check_application(url)
