import duckdb

con = duckdb.connect("data/imsa.duckdb", read_only=True)

# Average sector times for two drivers
con.sql("""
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
            AND driver_name IN ('Dudu Barrichello', 'Jose Maria Lopez')
            )
     SELECT
        driver_name,
        ROUND(AVG(lap_time_s1), 3) AS sector_1,
        ROUND(AVG(lap_time_s2), 3) AS sector_2,
        ROUND(AVG(lap_time_s3), 3) AS sector_3,
    FROM green_laps
    WHERE lap_time <= driver_best * 1.07
    GROUP BY driver_name
""").show()
