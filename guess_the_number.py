import random

def play_game():
    print("\n🎮 Welcome to Guess The Number Game!")
    print("Select Difficulty Level:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-200, 5 attempts)")

    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        n = random.randint(1, 50)
        max_attempts = 10
    elif choice == "2":
        n = random.randint(1, 100)
        max_attempts = 7
    elif choice == "3":
        n = random.randint(1, 200)
        max_attempts = 5
    else:
        print("Invalid choice! Defaulting to Medium.")
        n = random.randint(1, 100)
        max_attempts = 7

    attempts = 0

    while attempts < max_attempts:
        try:
            guess = int(input("Guess the number: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        attempts += 1

        if guess > n:
            print("Lower number please.")
        elif guess < n:
            print("Higher number please.")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            return

        print(f"Attempts left: {max_attempts - attempts}")

    print(f"❌ Game Over! The correct number was {n}.")


# Main loop for replay
while True:
    play_game()
    again = input("\nDo you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing! 👋")
        break