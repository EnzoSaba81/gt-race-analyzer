import duckdb


def show_results(con, race):
    """shows the final classification of the class"""
    rows = con.sql(
        """
        SELECT
            car,
            team_name,
            MAX(lap) AS laps,
            MAX(session_time) AS finish_time
        FROM laps
        WHERE series = $series
          AND event = $event
          AND session = 'race'
          AND class = $car_class
        GROUP BY car, team_name
        ORDER BY laps DESC, finish_time ASC
    """,
        params=race,
    ).fetchall()

    if not rows:
        print("No results for this race")
        return

    winner_laps = rows[0][2]
    winner_time = rows[0][3]
    print(f"{'Pos':>3} {'Car':<5} {'Team':<28} {'Laps':>4} {'Gap':>10}")
    for position, (car, team, laps, finish_time) in enumerate(rows, start=1):
        if laps == winner_laps:
            gap = f"+{finish_time - winner_time:.3f}"
        else:
            gap = f"+{winner_laps - laps} laps"
        print(f"{position:>3} #{car:<4} {team:<28} {laps:>4} {gap:>10}")


if __name__ == "__main__":
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    race = {"series": "wec-2025", "event": "Interlagos", "car_class": "LMGT3"}
    show_results(con, race)
