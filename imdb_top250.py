import pandas as pd
import requests
from bs4 import BeautifulSoup
import json


def scrape_imdb_top_250(output="imdb_top_250.csv"):
    url = "https://www.imdb.com/chart/top/"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept": "text/html,application/xhtml+xml",
    }

    response = requests.get(url, headers=headers, timeout=15)
    soup = BeautifulSoup(response.text, "html.parser")

    scripts = soup.find_all("script", type="application/ld+json")

    data = None
    for s in scripts:
        try:
            j = json.loads(s.string)
            if isinstance(j, dict) and "itemListElement" in j:
                data = j
                break
        except:
            pass

    if data is None:
        print("IMDb data not found")
        return

    movies = []
    for item in data["itemListElement"]:
        movie = item["item"]

        year = (
            movie.get("datePublished")
            or movie.get("releaseDate")
            or movie.get("dateCreated")
            or ""
        )

        movies.append({
            "Title": movie.get("name", ""),
            "Year": str(year)[:4],
            "Rating": movie.get("aggregateRating", {}).get("ratingValue", "")
        })

    df = pd.DataFrame(movies)
    df.to_csv(output, index=False)
    print("Saved", len(df), "movies")


if __name__ == "__main__":
    scrape_imdb_top_250()


