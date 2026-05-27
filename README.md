# NBA Player Value Lab

Small Python tool for ranking NBA players by rough trade value.

The score combines production, age, salary, and contract length. It is basic on purpose, but it gives a quick way to compare players in a trade simulator.

## Run

```bash
python -m nba_value_lab data/sample_players.csv
```

## Formula

```text
production = points + 0.7 * rebounds + 0.7 * assists + 1.2 * bpm
age_factor = 1.15 if age < 25
           = 0.90 if age > 32
           = 1.00 otherwise
salary_penalty = salary_millions * 0.18
contract_bonus = years_left * 0.8
value = production * age_factor - salary_penalty + contract_bonus
```

The result is not meant to replace real scouting or cap analysis. It is just a simple ranking model for experiments.
