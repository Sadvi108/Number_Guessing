import random

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    
    # Difficulty selection
    print("\nChoose a difficulty level:")
    
    print("1. Easy (10 attempts)")
    print("2. Medium (7 attempts)")
    print("3. Hard (5 attempts)")
    
    while True:
        choice = input("Enter 1,2, or 3 to select difficulty: ")
        if choice == "1":
            attempts = 10
            break
        elif choice == "2":
            attempts = 7
            break
        elif choice == "3":
            attempts = 5
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")
            
            
    # Generate random number
    secret_number = random.randint(1, 100)
    print(f"\n You have {attempts} attempts to guess the number!\n")
    
    # Game Loop
    while attempts > 0:
        try:
            guess = int(input("Make a guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess == secret_number:
            print(f"Congratulations!! You guessed it right! The number was {secret_number}.")
            break
        elif guess < secret_number:
            print("Too low! Try a higher number.")
        else:
            print("Too high! Try a lower number")

        attempts -= 1
        print(f"Attempts remaining: {attempts}\n")
    if attempts == 0:
        print(f"You have run out of attempts. The correct number was {secret_number}")
    print("Thanks for playing!")
    
if __name__ == "__main__":
    number_guessing_game()
