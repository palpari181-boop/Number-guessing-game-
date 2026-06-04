import random

def play_game():
    print("\n🎮 Welcome to Number Guessing Game!")

    # Difficulty Selection
    print("\nSelect Difficulty:")
    print("1. Easy (1-50)")
    print("2. Medium (1-100)")
    print("3. Hard (1-200)")

    while True:
        choice = input("Enter choice (1/2/3): ")

        if choice == "1":
            max_num = 50
            break
        elif choice == "2":
            max_num = 100
            break
        elif choice == "3":
            max_num = 200
            break
        else:
            print("❌ Invalid choice! Try again.")

    secret_number = random.randint(1, max_num)
    attempts = 0

    print(f"\n🔢 I have selected a number between 1 and {max_num}.")
    print("Can you guess it?")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("⬇️ Too Low! Try again.")
            elif guess > secret_number:
                print("⬆️ Too High! Try again.")
            else:
                print("\n🎉 Congratulations!")
                print(f"✅ You guessed the number {secret_number} correctly.")
                print(f"📊 Attempts Taken: {attempts}")

                # Performance Rating
                if attempts <= 3:
                    print("🏆 Excellent Performance!")
                elif attempts <= 7:
                    print("🌟 Very Good!")
                elif attempts <= 10:
                    print("👍 Good Job!")
                else:
                    print("😊 Keep Practicing!")

                break

        except ValueError:
            print("❌ Please enter a valid number.")

# Main Program
while True:
    play_game()

    again = input("\n🔄 Do you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("\n👋 Thanks for playing!")
        break