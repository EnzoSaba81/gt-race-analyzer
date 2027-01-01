import duckdb

from utils import format_lap_time


def show_pit_stops(con, race):
    """shows pit stops and possible drive-through penalties"""
    # The fastest pass through the pit lane sets the limit for each circuit
    fastest = con.sql(
        """
        SELECT MIN(pit_time)
        FROM laps
        WHERE series = $series
          AND event = $event
          AND session = 'race'
          AND class = $car_class
    """,
        params=race,
    ).fetchall()[0][0]
    if fastest is None:
        print("No pit stops in this race")
        return
    pit_limit = float(fastest) * 1.15
    # Pit stops per car
    rows = con.sql(
        """
        SELECT
            car,
            COUNT(*) AS stops,
            MIN(pit_time) AS shortest_stop,
            AVG(pit_time) AS average_stop,
            SUM(pit_time) AS total_pit_time
        FROM laps
        WHERE series = $series
          AND event = $event
          AND session = 'race'
          AND class = $car_class
          AND pit_time >= $pit_limit 
        GROUP BY car
        ORDER BY total_pit_time
    """,
        params={**race, "pit_limit": pit_limit},
    ).fetchall()

    print(f"{'Car':<5} {'Stops':>5} {'Shortest':>10} {'Average':>10} {'Total':>10}")
    for car, stops, shortest, average, total in rows:
        print(
            f"#{car:<4} {stops:>5} {format_lap_time(shortest):>10} {format_lap_time(average):>10} {format_lap_time(total):>10}"
        )

    # Possible drive-through penalties
    con.sql(
        """
        SELECT car, driver_name, lap, pit_time, flags
        FROM laps
        WHERE series = $series
          AND event = $event
          AND session = 'race'
          AND class = $car_class
          AND pit_time < $pit_limit
        ORDER BY car
        """,
        params={**race, "pit_limit": pit_limit},
    ).show(max_rows=30)


if __name__ == "__main__":
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    race = {"series": "wec-2025", "event": "Interlagos", "car_class": "LMGT3"}
    show_pit_stops(con, race)
