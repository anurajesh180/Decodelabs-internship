print("====================================")
print("      AI RECOMMENDATION SYSTEM")
print("====================================")

# Dataset
recommendations = {
    "movies": [
        "Inception",
        "Interstellar",
        "Avengers",
        "The Dark Knight",
        "Avatar"
    ],
    "books": [
        "Atomic Habits",
        "The Alchemist",
        "Harry Potter",
        "Rich Dad Poor Dad",
        "Think and Grow Rich"
    ],
    "music": [
        "Shape of You",
        "Believer",
        "Perfect",
        "Blinding Lights",
        "Levitating"
    ],
    "sports": [
        "Cricket",
        "Football",
        "Badminton",
        "Basketball",
        "Tennis"
    ],
    "technology": [
        "Artificial Intelligence",
        "Machine Learning",
        "Python Programming",
        "Web Development",
        "Cyber Security"
    ]
}

print("\nAvailable Categories:")
for category in recommendations:
    print("-", category)

while True:
    choice = input("\nEnter your interest (or 'exit'): ").lower().strip()

    if choice == "exit":
        print("\nThank you for using the AI Recommendation System!")
        break

    elif choice in recommendations:
        print("\nRecommended for you:\n")

        for item in recommendations[choice]:
            print("✔", item)

    else:
        print("\nSorry! Category not found.")
        print("Please choose from the available categories.")