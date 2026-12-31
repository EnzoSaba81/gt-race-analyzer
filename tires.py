import duckdb

con = duckdb.connect("data/imsa.duckdb", read_only=True)

# Average lap time by estimated tire age
con.sql("""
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
    ORDER BY est_tire_age
""").show(max_rows=100)
