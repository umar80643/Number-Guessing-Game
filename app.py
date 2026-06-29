import random
import time

level = 1
score = 0
base_time_limit = 60

print("=" * 50)
print("🎯 WELCOME TO THE NUMBER GUESSING GAME 🎯")
print("=" * 50)
print("Each level becomes harder!")
print("✔ Larger number range")
print("✔ Less time")
print("✔ Earn points by guessing quickly")
print()

while True:

    guesses = 0

    start = 1
    end = level * 100

    time_limit = max(10, base_time_limit - (level - 1) * 10)

    answer = random.randint(start, end)

    print("\n" + "=" * 50)
    print(f"🎮 LEVEL {level}")
    print(f"🏆 Total Score : {score}")
    print(f"🎯 Guess a number between {start} and {end}")
    print(f"⏳ Time Limit : {time_limit} seconds")
    print("=" * 50)

    start_time = time.time()

    while True:

        elapsed = time.time() - start_time
        remaining = int(time_limit - elapsed)

        if remaining <= 0:
            print("\n⏰ TIME'S UP!")
            print(f"The correct number was {answer}")
            print(f"🏆 Final Score : {score}")
            quit()

        if remaining <= 10:
            print(f"\n⚠ Hurry! Only {remaining} seconds left!")
        else:
            print(f"\n⏳ Time Left : {remaining} sec")

        print(f"🎯 Attempts : {guesses}")
        print(f"🏆 Score : {score}")

        guess = input("\nEnter your guess: ")

        if not guess.isdigit():
            print("❌ Invalid input! Enter numbers only.")
            continue

        guess = int(guess)
        guesses += 1

        if guess < start or guess > end:
            print(f"🚫 Number must be between {start} and {end}")
            continue

        difference = abs(answer - guess)

        if guess < answer:

            if difference > 50:
                print("🥶 Way Too Low!")
            elif difference > 20:
                print("📉 Too Low!")
            elif difference > 5:
                print("🙂 Little Low!")
            else:
                print("🔥 Very Close! Go a little higher!")

        elif guess > answer:

            if difference > 50:
                print("🥶 Way Too High!")
            elif difference > 20:
                print("📈 Too High!")
            elif difference > 5:
                print("🙂 Little High!")
            else:
                print("🔥 Very Close! Go a little lower!")

        else:

            total_time = time.time() - start_time

            remaining_bonus = max(0, remaining * 5)
            attempt_penalty = guesses * 2

            level_score = 100 + remaining_bonus - attempt_penalty

            if level_score < 0:
                level_score = 0

            score += level_score

            print("\n" + "=" * 50)
            print("🎉 CONGRATULATIONS!")
            print("=" * 50)
            print(f"✅ Correct Number : {answer}")
            print(f"🏅 Level Completed : {level}")
            print(f"🎯 Attempts : {guesses}")
            print(f"⏱ Time Taken : {total_time:.2f} sec")
            print(f"⭐ Level Score : {level_score}")
            print(f"🏆 Total Score : {score}")
            print("=" * 50)

            level += 1

            input("\nPress Enter for the next level...")
            break