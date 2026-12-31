import duckdb
from utils import format_lap_time


def show_race_pace(con: duckdb.DuckDBPyConnection, race):

    # Race pace: green flag laps, no pit stops, within 107% of the driver's best
    rows = con.sql(
        """
        WITH green_laps AS (
            SELECT
                driver_name,
                car,
                lap_time,
                MIN(lap_time) OVER (PARTITION BY driver_name) AS driver_best
            FROM laps
            WHERE series = $series
            AND event = $event
            AND session = 'race'
            AND class = $car_class
            AND flags = 'GF'
            AND pit_time IS NULL
        )
        SELECT
            driver_name,
            car,
            COUNT(*) AS laps,
            MIN(lap_time) AS best_lap,
            AVG(lap_time) AS avg_lap
        FROM green_laps
        WHERE lap_time <= driver_best * 1.07
        GROUP BY driver_name, car
        ORDER BY best_lap
        """,
        params=race,
    ).fetchall()

    print(f"{'Driver':<25} {'Car':<5} {'Laps':>4} {'Best lap':>9} {'Avg lap':>9}")
    for name, car, laps, best_lap, avg_lap in rows:
        print(
            f"{name:<25} #{car:<4} {laps:>4} {format_lap_time(best_lap):>9} {format_lap_time(avg_lap):>9}"
        )


if __name__ == "__main__":
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    race = {"series": "wec-2025", "event": "Interlagos", "car_class": "LMGT3"}
    show_race_pace(con, race)
