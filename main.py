"""Console game: Bulls & Cows."""

import random
from typing import Tuple

SEP = "-" * 47
NUM_LEN = 4


def generate_secret(n: int = NUM_LEN) -> str:
    """Generate secret number with unique digits, no leading zero."""
    digits = [str(d) for d in range(10)]
    first = random.choice(digits[1:])  # cannot start with 0
    rest = random.sample([d for d in digits if d != first], n - 1)
    return first + "".join(rest)


def validate_guess(guess: str, n: int = NUM_LEN) -> Tuple[bool, str]:
    """Check input validity."""
    if len(guess) != n:
        return False, f"Input must be {n} digits long."
    if not guess.isdigit():
        return False, "Input must contain only digits."
    if guess[0] == "0":
        return False, "Number cannot start with zero."
    if len(set(guess)) != n:
        return False, "Digits must be unique."
    return True, ""


def score(secret: str, guess: str) -> Tuple[int, int]:
    """Return (bulls, cows)."""
    bulls = sum(s == g for s, g in zip(secret, guess))
    common = sum(min(secret.count(d), guess.count(d)) for d in set(guess))
    cows = common - bulls
    return bulls, cows


def plural(n: int, singular: str, plural_form: str) -> str:
    """Return correct singular/plural word."""
    return singular if n == 1 else plural_form


def intro() -> None:
    print("Hi there!")
    print(SEP)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print(SEP)
    print("Enter a number:")
    print(SEP)


def play() -> None:
    intro()
    secret = generate_secret(NUM_LEN)
    attempts = 0
    while True:
        guess = input(">>> ").strip()
        ok, msg = validate_guess(guess, NUM_LEN)
        if not ok:
            print(msg)
            print(SEP)
            continue
        attempts += 1
        bulls, cows = score(secret, guess)
        b_word = plural(bulls, "bull", "bulls")
        c_word = plural(cows, "cow", "cows")
        print(f"{bulls} {b_word}, {cows} {c_word}")
        print(SEP)
        if bulls == NUM_LEN:
            print("Correct, you've guessed the right number")
            print(f"in {attempts} {'guess' if attempts == 1 else 'guesses'}!")
            print(SEP)
            print("That's amazing!")
            break


def main() -> None:
    play()


if __name__ == "__main__":
    main()
