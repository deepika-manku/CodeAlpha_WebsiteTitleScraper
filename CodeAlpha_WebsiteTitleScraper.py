import requests
import re

print("=" * 45)
print("      WEBSITE TITLE SCRAPER")
print("=" * 45)

while True:
    url = input("\nEnter the website URL: ").strip()

    if not url.startswith(("http://", "https://")):
        print("Invalid URL. Please start with http:// or https://")
        continue

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        html = response.text

        match = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)

        if match:
            title = match.group(1).strip()

            with open("website_title.txt", "a", encoding="utf-8") as file:
                file.write(f"Website URL: {url}\n")
                file.write(f"Website Title: {title}\n")
                file.write("-" * 50 + "\n")

            print("\nTitle extracted successfully!")
            print("Website Title:", title)

        else:
            print("Title tag not found.")

    except requests.exceptions.RequestException as e:
        print("Error:", e)

    choice = input("\nDo you want to scrape another website? (yes/no): ").lower().strip()

    if choice not in ["yes", "y"]:
        print("\nThank you for using Website Title Scraper!")
        break