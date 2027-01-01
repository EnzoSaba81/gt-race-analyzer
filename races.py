import duckdb


def choose(title, options):
    """shows a numbered list and returns the chosen option"""
    print(title)
    for number, option in enumerate(options, start=1):
        print(f"{number}. {option}")
    while True:
        answer = input("Option: ")
        if answer.isdigit() and 1 <= int(answer) <= len(options):
            return options[int(answer) - 1]
        print("Invalid option")


def choose_race(con):
    """asks for a championship, class and event, and returns the race"""
    rows = con.sql("""
        SELECT DISTINCT series
        FROM laps
        WHERE session = 'race'
          AND class IN ('GTD', 'GTDPRO', 'LMGT3')
        ORDER BY series
    """).fetchall()
    series = choose("Championship", [row[0] for row in rows])
    rows = con.sql(
        """
        SELECT DISTINCT class
        FROM laps
        WHERE session = 'race'
          AND series = $series
          AND class IN ('GTD', 'GTDPRO', 'LMGT3')
        ORDER BY class
    """,
        params={"series": series},
    ).fetchall()
    car_class = choose("Class", [row[0] for row in rows])

    rows = con.sql(
        """
        SELECT DISTINCT event
        FROM laps
        WHERE session = 'race'
          AND series = $series
          AND class = $car_class
        ORDER BY event
    """,
        params={"series": series, "car_class": car_class},
    ).fetchall()
    event = choose("Event", [row[0] for row in rows])

    return {"series": series, "event": event, "car_class": car_class}


if __name__ == "__main__":
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    print(choose_race(con))
