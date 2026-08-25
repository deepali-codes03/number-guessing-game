import random
while True:
    number = random.randint(1, 100)
    attempts = 5
    for attempt in range(1, attempts + 1):
        guess = int(input("Guess a number between 1 and 100: "))
        if guess == number:
            print("🎉 Correct! You guessed it!") 
            print("You guessed it in", attempt, "attempts.")  
            break
        elif guess < number:
            print("📉 Too low! Try again.")
        else:
            print("📈 Too high! Try again.") 
    else:
        print("😔 You ran out of attempts.")
        print("The number was", number)
    play_again = input("Do you want to play again? (yea/no): ")
    if play_again == "no":
        print("Thanks for playing! 👋")
        break
