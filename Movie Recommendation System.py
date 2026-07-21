#  Movie Recommendation System
movies = [
    {"title": "Avengers: Endgame", "genre": "Action"},
    {"title": "John Wick", "genre": "Action"},
    {"title": "Mission Impossible", "genre": "Action"},
    {"title": "The Dark Knight", "genre": "Action"},
    {"title": "The Conjuring", "genre": "Horror"},
    {"title": "Insidious", "genre": "Horror"},
    {"title": "Annabelle", "genre": "Horror"},
    {"title": "Fifty shades Freed", "genre": "Romance"},
    {"title": "Ask me what you want", "genre": "Romance"},
    {"title": "wuthering heights", "genre": "Romance"},
    {"title": "Beautiful disaster", "genre": "Romance"},
    {"title": "Here now", "genre": "Romance"},
    {"title": "3 Idiots", "genre": "Comedy"},
    {"title": "Golmaal", "genre": "Comedy"},
    {"title": "Hera Pheri", "genre": "Comedy"},
    {"title": "Interstellar", "genre": "Sci-Fi"},
    {"title": "Inception", "genre": "Sci-Fi"},
    {"title": "The Martian", "genre": "Sci-Fi"}
]

# Function to recommend movies
def recommend_movies(preferred_genre):
    recommendations = []

    for movie in movies:
        if movie["genre"].lower() == preferred_genre.lower():
            recommendations.append(movie["title"])

    return recommendations

print("=" * 45)
print("      Movie Recommendation System")
print("=" * 45)

print("\nAvailable Genres:")
genres = sorted(set(movie["genre"] for movie in movies))
for genre in genres:
    print("-", genre)

choice = input("\nEnter your favorite genre: ")

result = recommend_movies(choice)

if result:
    print("\nRecommended Movies for You:")
    for i, movie in enumerate(result, 1):
        print(f"{i}. {movie}")
else:
    print("\nSorry! No movies found for this genre.")

while True:
    again = input("\nDo you want another recommendation? (yes/no): ").lower()

    if again == "yes":
        choice = input("\nEnter another genre: ")
        result = recommend_movies(choice)

        if result:
            print("\nRecommended Movies:")
            for i, movie in enumerate(result, 1):
                print(f"{i}. {movie}")
        else:
            print("\nNo movies found for this genre.")

    elif again == "no":
        print("\nThank you for using the Movie Recommendation System!")
        break

    else:
        print("Please enter 'yes' or 'no'.")