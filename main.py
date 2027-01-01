import duckdb

from compare import show_race_pace
from pits import show_pit_stops
from races import choose_race
from sectors import show_sectors
from tires import show_tire_wear
from results import show_results

MENU = """
1. Pit stops and penalties
2. Tire wear
3. Race pace
4. Compare two drivers by sector
5. Change race
6. Race results
0. Exit
"""


def main():
    """shows the menu and runs the chosen option"""
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    race = choose_race(con)
    while True:
        print(
            f"\nGT Race Analyzer - {race['event']} {race['series']} ({race['car_class']})"
        )
        print(MENU)
        option = input("Option: ")
        if option == "1":
            show_pit_stops(con, race)
        elif option == "2":
            show_tire_wear(con, race)
        elif option == "3":
            show_race_pace(con, race)
        elif option == "4":
            driver1 = input("First driver: ")
            driver2 = input("Second driver: ")
            show_sectors(con, race, driver1, driver2)
        elif option == "5":
            race = choose_race(con)
        elif option == "6":
            show_results(con, race)
        elif option == "0":
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
