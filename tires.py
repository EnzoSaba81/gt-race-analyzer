import duckdb
from utils import format_lap_time


def show_tire_wear(con):
    """shows the average lap time by estimated tire age"""

    rows = con.sql("""
        SELECT
            est_tire_age,
            COUNT(*) AS laps,
            ROUND(AVG(lap_time), 3) AS avg_lap
        FROM laps
        WHERE series = 'wec-2025'
        AND event = 'Interlagos'
        AND session = 'race'
        AND class = 'LMGT3'
        AND flags = 'GF'
        AND pit_time IS NULL
        AND lap_time < 101
        GROUP BY est_tire_age
        HAVING COUNT(*) >= 20
        ORDER BY est_tire_age
    """).fetchall()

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
    show_tire_wear(con)
