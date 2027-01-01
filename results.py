import duckdb


def show_results(con, race):
    """shows the final classification of the class"""
    con.sql(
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
    ).show(max_rows=60)


if __name__ == "__main__":
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    race = {"series": "wec-2025", "event": "Interlagos", "car_class": "LMGT3"}
    show_results(con, race)
