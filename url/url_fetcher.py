import requests
import re
from bs4 import BeautifulSoup
import urllib

DANGEROUS_WORDS = ["bomb", "kill", "murder", "terror", "terrorist", "terrorists", "terrorism"]


def main():
    url = input("Give me a valid URL to download? ").strip()

    if not url:
        return
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        url = urllib.parse.quote(url, safe=':/?&=#')
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        content_type = response.headers.get('Content-Type', '').lower()

        if 'text/html' in content_type:
            try:
                soup = BeautifulSoup(response.text, 'html.parser')
                clean_text = soup.get_text(separator=' ')

                count = 0
                for word in DANGEROUS_WORDS:
                    pattern = rf"\b{word}\b"
                    matches = re.findall(pattern, clean_text, flags=re.IGNORECASE)
                    count += len(matches)

                print(f"Number of dangerous words: {count}")
            except Exception:
                print("Error processing HTML content.")
        else:
            print("The page content is not in HTML format.")

        path = input("Give me a valid path to save the contents? ").strip()

        if path:
            try:
                with open(path, "wb") as file:
                    file.write(response.content)
                print(f"Saving succeeded to: {path}")
            except Exception as e:
                print(f"Saving failed: {e}")

        else:
            print("Saving failed: Path is empty.")
    except Exception as e:
        print(f"Error opening URL: {url}")

if __name__ == "__main__":
    main()