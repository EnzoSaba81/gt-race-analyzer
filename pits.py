import duckdb

from utils import format_lap_time


def show_pit_stops(con):
    """shows pit stops and possible drive-through penalties"""
    # Pit stops per car
    rows = con.sql("""
        SELECT
            car,
            COUNT(*) AS stops,
            MIN(pit_time) AS shortest_stop,
            AVG(pit_time) AS average_stop,
            SUM(pit_time) AS total_pit_time
        FROM laps
        WHERE series = 'wec-2025'
          AND event = 'Interlagos'
          AND session = 'race'
          AND class = 'LMGT3'
          AND pit_time >= 30
        GROUP BY car
        ORDER BY total_pit_time
    """).fetchall()

    print(f"{'Car':<5} {'Stops':>5} {'Shortest':>10} {'Average':>10} {'Total':>10}")
    for car, stops, shortest, average, total in rows:
        print(
            f"#{car:<4} {stops:>5} {format_lap_time(shortest):>10} {format_lap_time(average):>10} {format_lap_time(total):>10}"
        )

    # Possible drive-through penalties
    con.sql("""
        SELECT car, driver_name, lap, pit_time, flags
        FROM laps
        WHERE series = 'wec-2025'
          AND event = 'Interlagos'
          AND session = 'race'
          AND class = 'LMGT3'
          AND pit_time < 30
        ORDER BY car
    """).show(max_rows=30)


if __name__ == "__main__":
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    show_pit_stops(con)
