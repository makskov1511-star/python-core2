
import random
import csv
from datetime import datetime
import os

categories = {
    "Fruits": ["apple", "banana", "orange", "grape"],
    "Vegetables": ["carrot", "potato", "tomato", "cucumber"],
    "Cars": ["bmw", "audi", "mercedes", "toyota"],
    "Animals": ["dog", "cat", "lion", "tiger"],
    "Sports": ["football", "basketball", "tennis", "boxing"]
}

filename = "records.txt"

name = input("Enter your name: ")

print("\nChoose a category:")

for category in categories:
    print(category)

choice = input("\nEnter category: ").capitalize()

if choice in categories:

    word = random.choice(categories[choice])
    attempts = 0

    print("\nGuess the word!")

    while True:
        answer = input("Your guess: ").lower()
        attempts += 1

        if answer == word:
            print("Correct! You win!")
            print("Attempts:", attempts)

            with open(filename, "a", newline="") as file:
                writer = csv.writer(file)
                date = datetime.now().strftime("%d.%m.%Y")
                writer.writerow([name, attempts, date])

            break

        else:
            print("Wrong! Try again.")

    print("\n===== LEADERBOARD =====")

    if os.path.exists(filename):
        with open(filename, "r") as file:
            reader = csv.reader(file)
            records = list(reader)

        records.sort(key=lambda x: int(x[1]))

        for i, record in enumerate(records, 1):
            print(
                i, ". Name:", record[0],
                "| Attempts:", record[1],
                "| Date:", record[2]
            )

else:
    print("Invalid category!")
