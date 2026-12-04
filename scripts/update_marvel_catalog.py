#!/usr/bin/env python3
"""Build the Marvel addon catalog from the original list and Catalogue FR dates."""

import json
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
LIST_URL = (
    "https://mdblist.com/lists/rip/"
    "marvel-cinematic-universe-mcu-in-universe-chronological-order/json/"
)
METADATA_URL = "https://nuvio-assets.xnzxflix.workers.dev/meta/movie"
CATALOG = ROOT / "addon/catalog/movie/marvel-sorties.json"


def fetch_json(url):
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "Nuvio-Ultimate-FR/1.0"})
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def catalog_item(entry):
    movie_id = entry.get("imdb_id") or f"tmdb:{entry['id']}"
    metadata = fetch_json(f"{METADATA_URL}/{quote(movie_id)}.json")["meta"]
    premiered = date.fromisoformat(metadata["released"][:10])
    item = {
        "id": movie_id,
        "type": "movie",
        "name": metadata["name"],
        "released": metadata["released"],
        "releaseInfo": str(premiered.year),
    }
    if metadata.get("poster"):
        item["poster"] = metadata["poster"]
    return premiered, item


def main():
    titles = [entry for entry in fetch_json(LIST_URL) if entry["mediatype"] == "movie"]
    if not titles:
        raise ValueError("The Marvel list returned no movies.")

    with ThreadPoolExecutor(max_workers=5) as pool:
        dated_movies = list(pool.map(catalog_item, titles))

    dated_movies.sort(key=lambda result: result[0])
    items = [item for _, item in dated_movies]
    if len({item["id"] for item in items}) != len(items):
        raise ValueError("The Marvel list returned duplicate movie IDs.")

    CATALOG.write_text(json.dumps({"metas": items}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(items)} films classés par date de sortie.")


if __name__ == "__main__":
    main()
