import duckdb

con = duckdb.connect("data/imsa.duckdb", read_only=True)

# Total number of laps
con.sql("SELECT COUNT(*) FROM laps").show()

# Laps per championship
con.sql("""
    SELECT series, COUNT(*) AS total
    FROM laps
    GROUP BY series
    ORDER BY total DESC
""").show(max_rows=100)

# Laps per class
con.sql("""
    SELECT class, COUNT(*) AS total
    FROM laps
    GROUP BY class
    ORDER BY total DESC
""").show(max_rows=100)


# Sessions per event
con.sql("""
    SELECT event, session, COUNT(*) AS total
    FROM laps
    WHERE series = 'imsa-2026' AND class = 'GTDPRO'
    GROUP BY event, session
    ORDER BY event, session
""").show(max_rows=100)

# Sessions per event
con.sql("""
    SELECT event, session, COUNT(*) AS total
    FROM laps
    WHERE series = 'wec-2025' AND class = 'LMGT3'
    GROUP BY event, session
    ORDER BY event, session
""").show(max_rows=100)

# Laps per flag for one driver
con.sql("""
    SELECT flags, COUNT(*) AS total
    FROM laps
    WHERE series = 'wec-2025'
    AND event = 'Interlagos'
    AND session = 'race'
    AND driver_name = 'Dudu Barrichello'
    GROUP BY flags
    """).show(max_rows=100)

# What does event_results contain?
con.sql("DESCRIBE event_results").show(max_rows=100)
con.sql("SELECT * FROM event_results LIMIT 5").show()
