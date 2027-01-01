"""
GUESS THE NUM \u2014 LIKO Edition
A small terminal horror game. All danger is fictional:
no real files are created, changed, or deleted.
"""

import random

DIFFICULTIES = {
    "1": ("EASY", 1, 50, 12),
    "2": ("NORMAL", 1, 100, 10),
    "3": ("HARD", 1, 250, 9),
}

def evaluate_guess(guess, answer):
    """Return a short hint for a valid guess."""
    if guess < answer:
        return "LOW"
    if guess > answer:
        return "HIGH"
    return "WIN"


def choose_difficulty():
    print("\n[ SELECT DIFFICULTY ]")
    print("1) EASY   \u2014 1 to 50   | 12 chances")
    print("2) NORMAL \u2014 1 to 100  | 10 chances")
    print("3) HARD   \u2014 1 to 250  | 9 chances")
    while True:
        choice = input("\n> ").strip()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("[!] Choose 1, 2, or 3.")


def play_round():
    name, low, high, max_attempts = choose_difficulty()
    answer = random.randint(low, high)
    attempts_left = max_attempts
    guesses = set()

    print("\n" + "=" * 44)
    print("       GUESS THE NUM // SYSTEM ONLINE")
    print("=" * 44)
    print(f"[MODE] {name}")
    print(f"[RANGE] {low} - {high}")
    print(f"[CHANCES] {max_attempts}")
    print("\nThe system is watching. Find the number.")
    print("Type Q any time to leave the round.")
    print("-" * 44)

    while attempts_left > 0:
        raw = input(f"\n[{attempts_left} LEFT] Your guess: ").strip()

        if raw.lower() in {"q", "quit", "exit"}:
            print("\n[ROUND ABORTED] No files were touched.")
            return False

        try:
            guess = int(raw)
        except ValueError:
            print("[!] Enter a whole number.")
            continue

        if not low <= guess <= high:
            print(f"[!] Number must be between {low} and {high}.")
            continue

        if guess in guesses:
            print("[!] You already tried that number.")
            continue

        guesses.add(guess)
        attempts_left -= 1
        result = evaluate_guess(guess, answer)

        if result == "LOW":
            print("[SYSTEM] TOO LOW.")
        elif result == "HIGH":
            print("[SYSTEM] TOO HIGH.")
        else:
            score = max_attempts - attempts_left
            print("\n" + "*" * 44)
            print("             ACCESS GRANTED")
            print(f"       You found {answer} in {score} attempt(s)!")
            print("*" * 44)
            return True

        # A fictional countdown keeps the original horror-game flavor.
        print(f"[SIMULATION] {attempts_left} virtual file(s) remain.")

    print("\n" + "!" * 44)
    print("             SYSTEM FAILURE")
    print(f"       The hidden number was {answer}.")
    print("       This is only a game message.")
    print("       Your computer and files are safe.")
    print("!" * 44)
    return False


def main():
    print(r"""
  _   _  _____ _____ _____ _____   _____ _   _ _   _ __  __
 | \ | ||  ___/  ___|  ___|_   _| |_   _| | | | | | |  \/  |
 |  \| || |__ \ `--.| |__   | |     | | | | | | | | | .  . |
 | . ` ||  __| `--. \  __|  | |     | | | | | | | | | |\/| |
 | |\  || |___/\__/ / |___  | |     | | | |_| | |_| | |  | |
 \_| \_/\____/\____/\____/  \_/     \_/  \___/ \___/\_|  |_/
                    LIKO EDITION
    """)
    wins = 0
    rounds = 0

    while True:
        try:
            won = play_round()
            rounds += 1
            if won:
                wins += 1
            print(f"\n[SESSION] Wins: {wins} / Rounds: {rounds}")
            again = input("\nPlay again? [Y/n]: ").strip().lower()
            if again in {"n", "no", "q", "quit"}:
                break
        except (KeyboardInterrupt, EOFError):
            print("\n\n[EXIT] Session closed safely.")
            break

    print("\nThanks for playing GUESS THE NUM.")
    print("LIKO // SESSION OFFLINE")


if __name__ == "__main__":
    main()
