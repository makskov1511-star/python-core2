import random

categories = {
    "Fruits": ["apple", "banana", "orange", "grape"],
    "Vegetables": ["carrot", "potato", "tomato", "cucumber"],
    "Cars": ["bmw", "audi", "mercedes", "toyota"],
    "Animals": ["dog", "cat", "lion", "tiger"],
    "Sports": ["football", "basketball", "tennis", "boxing"]
}

print("Choose a category:")

for category in categories:
    print(category)

choice = input("Enter category: ")

if choice in categories:
    word = random.choice(categories[choice])
    print("Guess the word!")

    while True:
        answer = input("Your guess: ")

        if answer == word:
            print("Correct! You win!")
            break
        else:
            print("Wrong! Try again.")
else:
    print("Invalid category!")