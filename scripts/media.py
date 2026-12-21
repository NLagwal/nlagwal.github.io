#!/usr/bin/env python3

import json
import subprocess
import sys
import time

from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import yaml


ROOT = Path(__file__).resolve().parents[1]

HEADERS = {
    "User-Agent": "NLagwalPersonalSite/1.0 (https://nlagwal.github.io)"
}


def fetch(url):
    request = Request(url, headers=HEADERS)

    with urlopen(request, timeout=30) as response:
        return response.read()


def steam_cover(appid):

    params = urlencode({"appids": appid})

    result = json.loads(fetch(
        "https://store.steampowered.com/api/appdetails?" + params
    ))

    data = result[str(appid)]["data"]

    return data.get("capsule_image") or data["header_image"]


def cinema_cover(title):

    params = urlencode({
        "action": "query",
        "titles": title,
        "prop": "pageimages",
        "piprop": "thumbnail",
        "pithumbsize": 500,
        "pilicense": "any",
        "redirects": 1,
        "format": "json",
    })

    result = json.loads(fetch(
        "https://en.wikipedia.org/w/api.php?" + params
    ))

    page = next(iter(result["query"]["pages"].values()))

    return page["thumbnail"]["source"]


def save_image(url, destination):

    image = fetch(url)

    subprocess.run(
        [
            "magick", "-",
            "-resize", "720x720>",
            "-strip",
            "-quality", "82",
            str(destination),
        ],
        input=image,
        check=True,
    )


def import_collection(collection):

    data = ROOT / "data/interests" / f"{collection}.yaml"
    content = ROOT / "content/interests" / collection

    items = yaml.safe_load(data.read_text())["items"]

    for item in items:

        destination = content / item["cover"]

        if destination.exists():
            print(f"Already exists: {item['title']}")
            continue

        destination.parent.mkdir(parents=True, exist_ok=True)

        try:

            if collection == "games":
                url = steam_cover(item["steam_id"])
            else:
                url = cinema_cover(item["wikipedia"])

            save_image(url, destination)

            print(
                f"Downloaded: {item['title']} "
                f"({destination.stat().st_size / 1024:.1f} KB)"
            )

        except Exception as error:
            print(f"FAILED: {item['title']}: {error}")

        time.sleep(1.5)


for collection in sys.argv[1:] or ["cinema"]:

    if collection not in {"cinema", "games"}:
        raise SystemExit(f"Unsupported collection: {collection}")

    import_collection(collection)
