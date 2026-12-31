import duckdb

from pits import show_pit_stops

MENU = """
GT Race Analyzer - Interlagos 2025 (LMGT3)
1. Pit stops and penalties
0. Exit
"""


def main():
    """shows the menu and runs the chosen option"""
    con = duckdb.connect("data/imsa.duckdb", read_only=True)
    while True:
        print(MENU)
        option = input("Option: ")
        if option == "1":
            show_pit_stops(con)
        elif option == "0":
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
