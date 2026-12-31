import duckdb
from utils import format_lap_time


def show_tire_wear(con, race):
    """shows the average lap time by estimated tire age"""

    rows = con.sql(
        """
               WITH race_laps AS (
            SELECT
                *,
                LEAD(pit_time) OVER (PARTITION BY car ORDER BY lap) AS next_pit_time
            FROM laps
            WHERE series = $series
              AND event = $event
              AND session = 'race'
              AND class = $car_class
        ),
        green_laps AS (
            SELECT
                est_tire_age,
                lap_time,
                MIN(lap_time) OVER (PARTITION BY driver_name) AS driver_best
            FROM race_laps
            WHERE flags = 'GF'
              AND pit_time IS NULL
              AND next_pit_time IS NULL
        )
        SELECT
            est_tire_age,
            COUNT(*) AS laps,
            ROUND(AVG(lap_time), 3) AS avg_lap
        FROM green_laps
        WHERE lap_time <= driver_best * 1.07
        GROUP BY est_tire_age
        HAVING COUNT(*) >= 20
        ORDER BY est_tire_age
    """,
        params=race,
    ).fetchall()

    if not rows:
        print("Not enough laps to analyze tire wear")
        return

    new_tire = rows[0][2]
    print(f"{'Tire age':>8} {'Laps':>5} {'Avg lap':>9} {'Diff':>7}")
    for age, laps, avg_lap in rows:
        diff = avg_lap - new_tire
        print(f"{age:>8} {laps:>5} {format_lap_time(avg_lap):>9} {diff:>+7.3f}")


if __name__ == "__main__":
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    race = {"series": "wec-2025", "event": "Interlagos", "car_class": "LMGT3"}
    show_tire_wear(con, race)
