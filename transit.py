"""Local GTFS static reader. No live data or estimated arrivals are fabricated."""
import csv
import io
import json
import re
import unicodedata
import zipfile
from pathlib import Path

MAX_TABLE_BYTES = 50 * 1024 * 1024

def normalize(value):
    return "".join(c for c in unicodedata.normalize("NFKD", value.casefold()) if not unicodedata.combining(c))

def table(archive, filename, required):
    info = archive.getinfo(filename)
    if info.file_size > MAX_TABLE_BYTES:
        raise ValueError(f"Table too large: {filename}")
    with archive.open(info) as stream:
        reader = csv.DictReader(io.TextIOWrapper(stream, encoding="utf-8-sig", newline=""))
        if not set(required).issubset(reader.fieldnames or []):
            raise ValueError(f"Missing GTFS columns in {filename}")
        return list(reader)

def load_gtfs(path):
    with zipfile.ZipFile(Path(path)) as archive:
        routes = table(archive, "routes.txt", ["route_id", "route_short_name", "route_long_name"])
        stops = table(archive, "stops.txt", ["stop_id", "stop_name", "stop_lat", "stop_lon"])
        trips = table(archive, "trips.txt", ["route_id", "trip_id"])
        times = table(archive, "stop_times.txt", ["trip_id", "stop_id", "stop_sequence"])
    route_ids = {row["route_id"] for row in routes}
    locations = {}
    for row in stops:
        try:
            lat, lon = float(row["stop_lat"]), float(row["stop_lon"])
        except (ValueError, TypeError):
            continue
        if -90 <= lat <= 90 and -180 <= lon <= 180:
            locations[row["stop_id"]] = {"id":row["stop_id"],"name":row["stop_name"],"lat":lat,"lon":lon}
    trip_map = {row["trip_id"]:row for row in trips if row["route_id"] in route_ids}
    sequences = {}
    for row in times:
        if row["trip_id"] not in trip_map or row["stop_id"] not in locations:
            continue
        try:
            sequence = int(row["stop_sequence"])
        except (TypeError, ValueError):
            continue
        sequences.setdefault(row["trip_id"], []).append((sequence, row["stop_id"]))
    patterns = {}
    for trip_id, sequence in sequences.items():
        trip = trip_map[trip_id]
        ids = tuple(s for _,s in sorted(sequence))
        direction = trip.get("direction_id") or "unknown"
        headsign = trip.get("trip_headsign") or ""
        key = (trip["route_id"],direction,ids)
        patterns.setdefault(key, {"route_id":trip["route_id"],"direction":direction,"headsign":headsign,"stops":list(ids)})
    return {"routes":[{"id":r["route_id"],"code":r["route_short_name"],"name":r["route_long_name"]} for r in routes],
            "stops":locations,"patterns":list(patterns.values()),"mode":"static_gtfs"}

def search_routes(data, query):
    q = normalize(query.strip())
    return [r for r in data["routes"] if q in normalize(r["code"]+" "+r["name"])]
