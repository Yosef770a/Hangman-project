import random
import game
import iof
import data_words

def play(name: str, words: list[str], max_tries: int = 6) -> None:
    secret_word = random.choice(words)
    state = game.init_state(secret_word, max_tries)

    print(name, "Welcome to the game")

    while True:
        iof.print_status(state)
        ch = iof.prompt_guess(state["guessed"])
        is_true = game.apply_guess(state, ch)

        if is_true:
            print(f"good guess '{ch}' The letter exists in the word")
        else:
            print(f"Bad guess")

        if game.is_won(state):
            print("you win")
            iof.print_status(state)
            break

        if game.is_lost(state):
            print("you lost")
            iof.print_status(state)
            print(f'The word was "{state['secret']}"')
            break


def main():
    name = input("enter your name: ")
    words_list = data_words.words
    #["banana", "yossi", "yemot"]
    max_tries = int(input("enter your number of attempts: "))
    play(name, words_list, max_tries)


if __name__ == "__main__":
    main()
