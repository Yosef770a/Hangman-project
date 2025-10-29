def init_state(secret: str, max_tries: int) -> dict:
    # display = "_ " * len(secret)
    init = {
        "secret": secret,
        "display": ["_"] * len(secret),
        "guessed": set(),
        "guesses_wrong": 0,
        "max_tries": max_tries

    }
    return init


# print(init_state("yosefav", 4))

def validate_guess(ch: str, guessed: set[str]) -> tuple[bool, str]:
    ch = ch.strip().lower()
    if len(ch) != 1:
        return False, "Only one character"
    if not ch.isalpha():
        return False, "The option is a letter only."
    if ch in guessed:
        return False, "This letter has already been guessed."
    return True, "OK"


def apply_guess(state: dict, ch: str) -> bool:
    secret = state["secret"]
    state["guessed"].add(ch)
    if ch in secret:
        return True
    else:
        state["guesses_wrong"] += 1
        return False



def is_won(state: dict) -> bool:
    return set(state["secret"]).issubset(set(state["guessed"]))
     

def is_lost(state: dict) -> bool:
    if state.get("guesses_wrong") >= state.get("max_tries"):
        return True
    return False



def render_display(state: dict) -> str:
    secret = list(state.get("secret"))
    display_updated = ["_"] * len(secret)
    guessed = set(state.get("guessed", []))

    for i, ch in enumerate(secret):
        if ch in guessed:
            display_updated[i] = ch

    return "".join(display_updated)



# aa = init_state("yemot", 4)
# bb = render_display(aa)
# print(bb)

     