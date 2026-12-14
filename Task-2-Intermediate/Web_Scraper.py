# Intermediate-Task 2 
# Web Scraper - Task 2
# ------------------------------
import requests
from bs4 import BeautifulSoup
import csv
import os

url = "https://shadowfox.in/"

try:
    # ----- Download the page -----
    response = requests.get(url, timeout=10) # (timeout=10) raises a Timeouterror 
    response.raise_for_status()
    print("Status code:", response.status_code)

    # ----- Make the page searchable -----
    soup = BeautifulSoup(response.text, "html.parser")
    print("Title:", soup.title.text)

    # ----- Find many pieces at once -----
    headings = soup.find_all("h2")
    headings1 = soup.find_all("h1")
    links = soup.find_all("a")

    for b in headings1:
        print(b.text.strip())

    for h in headings:
        print(h.text.strip())

    for link in links:
        print(link.text.strip(), "->", link.get("href"))

    # ----- Collect the data into a list of rows -----
    rows = []

    for b in headings1:
        rows.append(["heading1", b.text.strip(), ""])

    for h in headings:
        rows.append(["heading2", h.text.strip(), ""])

    for link in links:
        rows.append(["link", link.text.strip(), link.get("href")])

    # ----- Save to CSV (next to this script) -----
    folder = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(folder, "shadowfox_data.csv")

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["TYPE", "TEXT", "URL"])
        writer.writerows(rows)

    print("Saved", len(rows), "rows to", filepath)

except requests.exceptions.Timeout:
    print("Error: the website took too long to respond.")

except requests.exceptions.ConnectionError:
    print("Error: could not connect. Check your internet or the URL.")

except requests.exceptions.HTTPError as e:
    print("Error: the server returned a bad status:", e)

except PermissionError:
    print("Error: cannot write the CSV. Is it open in Excel? Close it and try again.")

except Exception as e:
    print("Something unexpected went wrong:", e)


