import argparse

import duckdb


def find_driver(con, race, text):
    """returns the driver name that matches the text, or None"""
    rows = con.sql(
        """
        SELECT DISTINCT driver_name
        FROM laps
        WHERE series = $series
          AND event = $event
          AND session = 'race'
          AND class = $car_class
          AND driver_name ILIKE $name
    """,
        params={**race, "name": f"%{text.strip()}%"},
    ).fetchall()
    if len(rows) != 1:
        return None
    return rows[0][0]


def show_sectors(con, race, driver1, driver2):
    """compares two drivers by sector"""
    # Turn what the user typed into the full driver names
    driver1 = find_driver(con, race, driver1)
    driver2 = find_driver(con, race, driver2)
    if driver1 is None or driver2 is None:
        print("Driver not found, or more than one match")
        return

    # Average sector times for two drivers
    rows = con.sql(
        """
        WITH green_laps AS (
            SELECT
                *,
                MIN(lap_time) OVER (PARTITION BY driver_name) AS driver_best
            FROM laps
            WHERE series = $series
              AND event = $event
              AND session = 'race'
              AND class = $car_class
              AND flags = 'GF'
              AND pit_time IS NULL
              AND driver_name IN ($driver1, $driver2)
        )
        SELECT
            driver_name,
            ROUND(AVG(lap_time_s1), 3) AS sector_1,
            ROUND(AVG(lap_time_s2), 3) AS sector_2,
            ROUND(AVG(lap_time_s3), 3) AS sector_3
        FROM green_laps
        WHERE lap_time <= driver_best * 1.07
        GROUP BY driver_name
    """,
        params={**race, "driver1": driver1, "driver2": driver2},
    ).fetchall()

    times = {row[0]: row[1:] for row in rows}

    for driver in (driver1, driver2):
        if driver not in times:
            print(f"No clean laps for: {driver}")
            return

    print(f"{'Sector':<8} {driver1:>22} {driver2:>22} {'Diff':>8}")
    for i in range(3):
        time1 = times[driver1][i]
        time2 = times[driver2][i]
        diff = time1 - time2
        print(f"{i + 1:<8} {time1:>22.3f} {time2:>22.3f} {diff:>+8.3f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare two drivers by sector")
    parser.add_argument("--driver1", default="Dudu Barrichello", help="first driver")
    parser.add_argument("--driver2", default="Jose Maria Lopez", help="second driver")
    args = parser.parse_args()
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    race = {"series": "wec-2025", "event": "Interlagos", "car_class": "LMGT3"}
    show_sectors(con, race, args.driver1, args.driver2)
