import re
import sys
from concurrent.futures import ThreadPoolExecutor
import requests

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}


def check_link(url):
    try:
        response = requests.head(
            url, timeout=8, allow_redirects=True, headers=HEADERS
        )
        if response.status_code >= 400:
            response = requests.get(
                url, timeout=8, allow_redirects=True, headers=HEADERS, stream=True
            )
        return url, response.status_code
    except Exception as e:
        return url, str(e)


def find_links(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    links = re.findall(r"\[.*?\]\((https?://[^\)]+)\)", content)
    return sorted(set(links))


def main():
    target_file = "README.md"
    links = find_links(target_file)
    print(f"Found {len(links)} unique links in {target_file}. Checking...")

    with ThreadPoolExecutor(max_workers=12) as executor:
        results = list(executor.map(check_link, links))

    broken_links = [
        res
        for res in results
        if not isinstance(res[1], int) or (res[1] >= 400 and res[1] not in (403, 429))
    ]

    if broken_links:
        print("\nBroken Links Found:")
        for url, status in broken_links:
            print(f" - {url} (Status: {status})")
        sys.exit(1)
    else:
        print("\nAll links are working properly!")
        sys.exit(0)


if __name__ == "__main__":
    main()
