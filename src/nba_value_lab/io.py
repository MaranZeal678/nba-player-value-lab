import csv
from pathlib import Path

from .model import Player


def load_players(path: str) -> list[Player]:
    rows = []
    with Path(path).open(newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            rows.append(Player(
                name=row["name"],
                team=row["team"],
                age=int(row["age"]),
                points=float(row["points"]),
                rebounds=float(row["rebounds"]),
                assists=float(row["assists"]),
                bpm=float(row["bpm"]),
                salary_millions=float(row["salary_millions"]),
                years_left=int(row["years_left"]),
            ))
    return rows
