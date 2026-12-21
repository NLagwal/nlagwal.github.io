#!/usr/bin/env python3

import argparse
import hashlib
import re
import subprocess
import tempfile
import unicodedata

from collections import defaultdict
from pathlib import Path

import mutagen
import yaml


ROOT = Path(__file__).resolve().parents[1]
LIBRARY = Path.home() / "Music"

DATA = ROOT / "data/interests/music.yaml"
COVERS = ROOT / "content/interests/music/covers"

AUDIO = {
    ".flac", ".mp3", ".m4a", ".wav",
    ".opus", ".ogg", ".dsf", ".aiff"
}

IMAGES = {".jpg", ".jpeg", ".png", ".webp"}


def normalize(value):
    return unicodedata.normalize("NFKC", value).strip().casefold()


def tag(tags, *keys):
    for key in keys:
        value = tags.get(key)
        if value:
            if isinstance(value, (list, tuple)):
                return str(value[0]).strip()
            return str(value).strip()
    return ""


def scan():
    albums = {}

    for path in sorted(LIBRARY.rglob("*")):

        if path.suffix.lower() not in AUDIO:
            continue

        try:
            audio = mutagen.File(path, easy=True)

            if audio is None or audio.tags is None:
                continue

            tags = audio.tags

            title = tag(tags, "album")
            artist = tag(tags, "albumartist", "album_artist", "artist")
            date = tag(tags, "originaldate", "originalyear", "date", "year")

            if not title or not artist:
                continue

            year = re.search(r"\b\d{4}\b", date)

            key = (normalize(artist), normalize(title))

            if key not in albums:
                albums[key] = {
                    "artist": artist,
                    "title": title,
                    "year": int(year.group()) if year else None,
                    "tracks": [],
                }

            albums[key]["tracks"].append(path)

            if not albums[key]["year"] and year:
                albums[key]["year"] = int(year.group())

        except Exception:
            continue

    return albums


def load_collection():
    if DATA.exists():
        return yaml.safe_load(DATA.read_text()) or {"items": []}

    return {"items": []}


def save_collection(collection):
    DATA.parent.mkdir(parents=True, exist_ok=True)

    DATA.write_text(
        yaml.safe_dump(
            collection,
            allow_unicode=True,
            sort_keys=False,
        )
    )


def local_cover(tracks):
    names = {
        "cover", "folder", "front",
        "front cover", "front_cover", "album"
    }

    for directory in sorted({p.parent for p in tracks}):
        for path in sorted(directory.iterdir()):
            if (
                path.suffix.lower() in IMAGES
                and normalize(path.stem) in names
            ):
                return path

    return None


def optimize(source, destination):
    subprocess.run(
        [
            "magick", str(source),
            "-auto-orient",
            "-resize", "480x480>",
            "-strip",
            "-quality", "82",
            str(destination),
        ],
        check=True,
    )


def extract_cover(tracks, destination):

    cover = local_cover(tracks)

    if cover:
        print(f"Using local artwork: {cover}")
        optimize(cover, destination)
        return True

    with tempfile.TemporaryDirectory() as temp:

        raw = Path(temp) / "cover.png"

        for track in tracks:

            result = subprocess.run(
                [
                    "ffmpeg", "-v", "error", "-y",
                    "-i", str(track),
                    "-map", "0:v:0",
                    "-frames:v", "1",
                    str(raw),
                ],
                capture_output=True,
            )

            if result.returncode == 0 and raw.exists():

                print(f"Extracting artwork from: {track.name}")

                optimize(raw, destination)

                return True

    return False


def cover_filename(artist, title):

    identity = normalize(artist) + "|" + normalize(title)

    digest = hashlib.sha256(identity.encode()).hexdigest()[:12]

    slug = unicodedata.normalize(
        "NFKD", f"{artist}-{title}"
    ).encode("ascii", "ignore").decode()

    slug = re.sub(r"[^a-zA-Z0-9]+", "-", slug).strip("-").lower()

    return f"{slug or 'album'}-{digest}.webp"


def sort_key(album, mode):

    artist = normalize(album.get("artist", ""))
    title = normalize(album.get("title", ""))

    try:
        year = int(album.get("year") or 0)
    except (TypeError, ValueError):
        year = 0

    if mode == "album":
        return (title, artist, year)

    if mode == "year":
        return (-year, artist, title)

    if mode == "tracks":
        return (-len(album.get("tracks", [])), artist, title)

    return (artist, year or 9999, title)


def list_albums(query, sort_by="artist", min_tracks=0):

    albums = scan()

    for album in sorted(
        albums.values(),
        key=lambda a: sort_key(a, sort_by)
    ):

        label = f'{album["artist"]} {album["title"]}'

        if query and normalize(query) not in normalize(label):
            continue

        if len(album["tracks"]) < min_tracks:
            continue

        print(
            f'{album["artist"]} | '
            f'{album["title"]} | '
            f'{album["year"] or "?"} | '
            f'{len(album["tracks"])} tracks'
        )


def sort_collection(mode):

    collection = load_collection()

    items = collection.get("items", [])

    if mode != "curated":
        items.sort(key=lambda a: sort_key(a, mode))
        save_collection(collection)

    print(f"Collection contains {len(items)} entries.")
    print(f"Order: {mode}")


def add_album(artist, title, year=None, albums=None):

    if albums is None:
        albums = scan()

    key = (normalize(artist), normalize(title))

    album = albums.get(key)

    if not album:
        raise SystemExit("Album not found. Check the list command.")

    collection = load_collection()
    items = collection.setdefault("items", [])

    COVERS.mkdir(parents=True, exist_ok=True)

    filename = cover_filename(album["artist"], album["title"])
    destination = COVERS / filename

    if not destination.exists():

        if not extract_cover(album["tracks"], destination):
            raise SystemExit("No artwork found. Album not added.")

    entry = {
        "title": album["title"],
        "artist": album["artist"],
        "cover": f"covers/{filename}",
    }

    if year or album["year"]:
        entry["year"] = year or album["year"]

    for existing in items:

        if (
            normalize(existing.get("artist", "")),
            normalize(existing.get("title", ""))
        ) == key:

            existing.update(entry)
            break

    else:
        items.append(entry)

    save_collection(collection)

    print(f'Added: {album["artist"]} — {album["title"]}')
    print(f"Artwork: {destination.stat().st_size / 1024:.1f} KB")


def remove_album(artist, title):

    collection = load_collection()

    key = (normalize(artist), normalize(title))

    previous = collection.get("items", [])

    collection["items"] = [
        item for item in previous
        if (
            normalize(item.get("artist", "")),
            normalize(item.get("title", ""))
        ) != key
    ]

    save_collection(collection)

    print(f"Removed {len(previous) - len(collection['items'])} entry(s).")
    print("Original music and cover files retained.")


def add_many():

    import sys

    print("Scanning music library...")
    albums = scan()

    failed = []

    for line in sys.stdin:

        line = line.strip()

        if not line or line.startswith("#"):
            continue

        artist, title = map(str.strip, line.split("|", 1))

        try:
            add_album(artist, title, albums=albums)
        except (SystemExit, subprocess.CalledProcessError) as error:
            failed.append(line)
            print(f"Skipped: {line}: {error}")

    if failed:
        print("\\nFailed imports:")
        print("\\n".join(failed))


def find_tracks(queries):

    def compact(value):
        return "".join(
            c for c in normalize(value) if c.isalnum()
        )

    queries = [compact(q) for q in queries]
    results = set()

    for path in LIBRARY.rglob("*"):

        if path.suffix.lower() not in AUDIO:
            continue

        try:
            audio = mutagen.File(path, easy=True)

            if audio is None or audio.tags is None:
                continue

            tags = audio.tags

            title = tag(tags, "title")
            artist = tag(tags, "artist")
            album_artist = tag(tags, "albumartist", "album_artist", "artist")
            album = tag(tags, "album")

            if any(q in compact(title) for q in queries):
                results.add((title, artist, album_artist, album))

        except Exception:
            continue

    for title, artist, album_artist, album in sorted(results):
        print(f"{title} | {artist} | {album_artist} | {album}")


parser = argparse.ArgumentParser(
    description="Manage the website's music collection"
)

commands = parser.add_subparsers(dest="command", required=True)

listing = commands.add_parser("list")
listing.add_argument("query", nargs="?", default="")

listing.add_argument(
    "--sort",
    choices=["artist", "album", "year", "tracks"],
    default="artist",
)

listing.add_argument("--min-tracks", type=int, default=0)

sorting = commands.add_parser("sort")

sorting.add_argument(
    "--by",
    choices=["artist", "album", "year", "curated"],
    default="artist",
)


adding = commands.add_parser("add")
adding.add_argument("--artist", required=True)
adding.add_argument("--album", required=True)
adding.add_argument("--year", type=int)

commands.add_parser("add-many")

searching = commands.add_parser("find-track")
searching.add_argument("queries", nargs="+")


removing = commands.add_parser("remove")
removing.add_argument("--artist", required=True)
removing.add_argument("--album", required=True)

args = parser.parse_args()

if args.command == "list":
    list_albums(args.query, args.sort, args.min_tracks)

elif args.command == "sort":
    sort_collection(args.by)

elif args.command == "add":
    add_album(args.artist, args.album, args.year)

elif args.command == "find-track":
    find_tracks(args.queries)

elif args.command == "add-many":
    add_many()

elif args.command == "remove":
    remove_album(args.artist, args.album)
