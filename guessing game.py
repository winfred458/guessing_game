import random

def start_game():
    print("====================================")
    print("🎲 WELCOME TO THE NUMBER GUESSING GAME 🎲")
    print("====================================")
    print("I am thinking of a number between 1 and 20.")
    
    # 1. The computer picks a secret random number
    secret_number = random.randint(1, 20)
    attempts = 0
    
    # 2. Start a loop that keeps running until the player guesses right
    while True:
        try:
            # Get the player's guess
            guess = int(input("\nTake a guess: "))
            attempts += 1 # Count this attempt
            
            # 3. Check if the guess is too low, too high, or correct
            if guess < secret_number:
                print("📉 Too low! Try a higher number.")
            elif guess > secret_number:
                print("📈 Too high! Try a lower number.")
            else:
                print(f"\n🎉 CONGRATULATIONS! You guessed it in {attempts} attempts!")
                break # This stops the loop and ends the game
                
        except ValueError:
            print("⚠️ Invalid input! Please type a whole number between 1 and 20.")

# Run the game
if __name__ == "__main__":
    start_game()
