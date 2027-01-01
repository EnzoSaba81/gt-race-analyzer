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


if __name__ == "__main__":
    print(choose("Class", ["GTD", "GTDPRO", "LMGT3"]))