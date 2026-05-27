from dataclasses import dataclass


@dataclass
class Player:
    name: str
    team: str
    age: int
    points: float
    rebounds: float
    assists: float
    bpm: float
    salary_millions: float
    years_left: int


def age_factor(age: int) -> float:
    if age < 25:
        return 1.15
    if age > 32:
        return 0.90
    return 1.0


def value_score(player: Player) -> float:
    production = player.points + 0.7 * player.rebounds + 0.7 * player.assists + 1.2 * player.bpm
    salary_penalty = player.salary_millions * 0.18
    contract_bonus = player.years_left * 0.8
    return production * age_factor(player.age) - salary_penalty + contract_bonus


def rank_players(players: list[Player]) -> list[tuple[Player, float]]:
    rows = [(player, value_score(player)) for player in players]
    return sorted(rows, key=lambda row: row[1], reverse=True)
