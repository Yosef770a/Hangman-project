from game import validate_guess

def prompt_guess(guessed: set[str]) -> str:
    while True:
        ch = input("Enter a letter: ").strip().lower()
        ok, res = validate_guess(ch, guessed)
        if ok:
            return ch
        print(res)

            


from game import render_display

def print_status(state: dict) -> None:
    print()
    print("Word: ", render_display(state))
    print("Guessed:","".join(sorted(state["guessed"])) or "-")
    print("guesses_wrong: ", f"{state['guesses_wrong']}/{state['max_tries']}")
    print("")

