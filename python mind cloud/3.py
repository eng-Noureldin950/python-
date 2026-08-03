import random

rounds_played = 0
rounds_won = 0
total_score = 0

print("Welcome player")

while True:
    rounds_played += 1
    secret_number = random.randint(1, 100)
    attempts_left = 6
    won_this_round = False

    print("\nI'm thinking of a number between 1 and 100.")
    print("You have 6 attempts to guess it.")

    for attempt in range(1, 7):
        guess = int(input(f"Attempt {attempt}/6\nEnter your guess: "))
        attempts_left -= 1

        if guess == secret_number:
            won_this_round = True
            print("Congratulations!")
            print("You guessed the number")
            print(f"Guesses remaining: {attempts_left}")
            
            multiplier = attempts_left + 1
            points = 1 * multiplier
            total_score += points
            rounds_won += 1
            
            print(f"Multiplier: x{multiplier}")
            print(f"Points earned: {points}")
            print(f"Current Score: {total_score}")
            break
        else:
            diff = abs(secret_number - guess)
            if guess < secret_number:
                if diff > 15:
                    print("Too low")
                else:
                    print("Higher")
            else:
                if diff > 15:
                    print("Too high")
                else:
                    print("Lower")

    if not won_this_round:
        print(f"Out of attempts! The secret number was {secret_number}.")

    play_again = input("Play another round? (y/n): ").lower()
    if play_again != 'y':
        break

print("\n--- Game Stats ---")
print(f"Rounds Played: {rounds_played}")
print(f"Rounds Won: {rounds_won}")
print(f"Final Score: {total_score}")