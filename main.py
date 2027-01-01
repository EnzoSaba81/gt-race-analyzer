import duckdb
from pits import show_pit_stops
from tires import show_tire_wear
from compare import show_race_pace
from sectors import show_sectors

MENU = """
GT Race Analyzer - Interlagos 2025 (LMGT3)
1. Pit stops and penalties
2. Tire wear
3. Race pace
4. Compare two drivers by sector
0. Exit
"""


def main():
    """shows the menu and runs the chosen option"""
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    race = {"series": "wec-2025", "event": "Interlagos", "car_class": "LMGT3"}  # nueva
    while True:
        print(MENU)
        option = input("Option: ")
        if option == "1":
            show_pit_stops(con, race)
        elif option == "2":
            show_tire_wear(con,race)
        elif option == "3":
            show_race_pace(con,race)
        elif option == "4":
            driver1 = input("First driver:")
            driver2 = input("Second driver:")
            show_sectors(con, race, driver1, driver2)
        elif option == "0":
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
