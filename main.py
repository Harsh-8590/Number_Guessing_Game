import random

MAX_ATTEMPTS = 7

def check_level():
    while True:
        level = input("Enter difficulty level 1.Easy 2.Medium 3.Hard: ")
        if level == "1":
            return random.randint(1, 50)
        elif level == "2":
            return random.randint(1, 250)
        elif level == "3":
            return random.randint(1, 500)
        else:
            print("Please select 1 to 3!")

def play_game(x):
    count = 0
    print(f"You only have {MAX_ATTEMPTS} Attempts")
    while count < MAX_ATTEMPTS:
        try:
            intake = int(input("Enter Value: "))
        except ValueError:
            print("Enter Integer!")
            continue

        count += 1
        if x == intake:
            print(f"Correct! You guessed it in {count} attempts")
            return
        elif x < intake:
            print("Too high")
        else:
            print("Too low")

        if count < MAX_ATTEMPTS:
            print(f"Attempts left: {MAX_ATTEMPTS - count}")

    print(f"Attempts Finished! The number was {x}")

def play_again():
    y = input("Do you want to play again?(y/n): ").strip().lower()
    return y == "y" or y == "yes"

def main():
    while True:
        x = check_level()
        play_game(x)
        if not play_again():
            print("Thanks For Playing, Visit Again!")
            break

if __name__ == "__main__":
    main()
