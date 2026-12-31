import duckdb
import argparse


def show_sectors(con, driver1, driver2):
    """compares two drivers by sector"""

    con = duckdb.connect("data/imsa.duckdb", read_only=True)

    # Average sector times for two drivers
    rows = con.sql(
        """
        WITH green_laps AS (
            SELECT
                *,
                MIN(lap_time) OVER (PARTITION BY driver_name) AS driver_best
            FROM laps
            WHERE series = 'wec-2025'
                AND event = 'Interlagos'
                AND session = 'race'
                AND flags = 'GF'
                AND pit_time IS NULL
                AND driver_name IN (?, ?)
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
        params=[args.driver1, args.driver2],
    ).fetchall()

    times = {row[0]: row[1:] for row in rows}

    for driver in (args.driver1, args.driver2):
        if driver not in times:
            raise SystemExit(f"Driver not found: {driver}")

    print(f"{'Sector':<8} {args.driver1:>22} {args.driver2:>22} {'Diff':>8}")
    for i in range(3):
        time1 = times[args.driver1][i]
        time2 = times[args.driver2][i]
        diff = time1 - time2
        print(f"{i + 1:<8} {time1:>22.3f} {time2:>22.3f} {diff:>+8.3f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare two drivers by sector")
    parser.add_argument("--driver1", default="Dudu Barrichello", help="first driver")
    parser.add_argument("--driver2", default="Jose Maria Lopez", help="second driver")
    args = parser.parse_args()
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    show_sectors(con, args.driver1, args.driver2)
