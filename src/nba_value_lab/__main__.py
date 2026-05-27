import argparse

from .io import load_players
from .model import rank_players


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path")
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()

    players = load_players(args.csv_path)
    for idx, (player, score) in enumerate(rank_players(players)[:args.limit], start=1):
        print(f"{idx:>2}. {player.name:<22} {player.team:<4} {score:>6.2f}")


if __name__ == "__main__":
    main()
