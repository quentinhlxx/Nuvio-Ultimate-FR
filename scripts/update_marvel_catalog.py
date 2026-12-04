#!/usr/bin/env python3
"""Build the Marvel addon catalog in MCU story order."""

import json
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
METADATA_URL = "https://nuvio-assets.xnzxflix.workers.dev/meta/movie"
CATALOG = ROOT / "addon/catalog/movie/marvel-sorties.json"

# MCU Complete Timeline, restricted to the films and specials in the original folder.
# https://www.marvel.com/articles/movies/mcu-timeline-order-disney-plus
MARVEL_TIMELINE = (
    "tt0458339",  # Captain America: The First Avenger
    "tt3067038",  # Agent Carter
    "tt4154664",  # Captain Marvel
    "tt0371746",  # Iron Man
    "tt1228705",  # Iron Man 2
    "tt0800080",  # The Incredible Hulk
    "tt2011109",  # A Funny Thing Happened on the Way to Thor's Hammer
    "tt0800369",  # Thor
    "tt2011118",  # The Consultant
    "tt0848228",  # The Avengers
    "tt2247732",  # Item 47
    "tt1981115",  # Thor: The Dark World
    "tt1300854",  # Iron Man 3
    "tt3438640",  # All Hail the King
    "tt1843866",  # Captain America: The Winter Soldier
    "tt2015381",  # Guardians of the Galaxy
    "tt3896198",  # Guardians of the Galaxy Vol. 2
    "tt2395427",  # Avengers: Age of Ultron
    "tt0478970",  # Ant-Man
    "tt3498820",  # Captain America: Civil War
    "tt3480822",  # Black Widow
    "tt1825683",  # Black Panther
    "tt2250912",  # Spider-Man: Homecoming
    "tt1211837",  # Doctor Strange
    "tt3501632",  # Thor: Ragnarok
    "tt5095030",  # Ant-Man and the Wasp
    "tt4154756",  # Avengers: Infinity War
    "tt4154796",  # Avengers: Endgame
    "tt9376612",  # Shang-Chi and the Legend of the Ten Rings
    "tt6320628",  # Spider-Man: Far From Home
    "tt9032400",  # Eternals
    "tt10872600",  # Spider-Man: No Way Home
    "tt9419884",  # Doctor Strange in the Multiverse of Madness
    "tt9114286",  # Black Panther: Wakanda Forever
    "tt10648342",  # Thor: Love and Thunder
    "tt13623136",  # The Guardians of the Galaxy Holiday Special
    "tt10954600",  # Ant-Man and the Wasp: Quantumania
    "tt6791350",  # Guardians of the Galaxy Vol. 3
    "tt10676048",  # The Marvels
    "tt6263850",  # Deadpool & Wolverine
    "tt14513804",  # Captain America: Brave New World
    "tt20969586",  # Thunderbolts*
    "tt10676052",  # The Fantastic Four: First Steps
    "tt36042156",  # The Punisher: One Last Kill
    "tt22084616",  # Spider-Man: Brand New Day, placed using Sony's story synopsis
)


def fetch_json(url):
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "Nuvio-Ultimate-FR/1.0"})
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def catalog_item(movie_id):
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
    return item


def main():
    if len(set(MARVEL_TIMELINE)) != len(MARVEL_TIMELINE):
        raise ValueError("The Marvel timeline contains duplicate movie IDs.")

    with ThreadPoolExecutor(max_workers=5) as pool:
        items = list(pool.map(catalog_item, MARVEL_TIMELINE))
    CATALOG.write_text(json.dumps({"metas": items}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(items)} films dans l’ordre narratif du MCU.")


if __name__ == "__main__":
    main()
