import time

class MovieRatingSystem:
    def __init__(self):
        # System Requirement: Store movie titles and ratings using dictionaries.
        # Data Structure Choice: Dictionary
        # Why: Dictionaries provide O(1) average time complexity for lookups by title,
        # which is the most frequent operation (finding a movie to rate or view).
        # Structure: { 'Title': { 'tags': ['Action', ...], 'ratings': [4.5, 3.2, ...] } }
        self.movies = {}
        
        # We also track specific ratings made by the 'current user' in this session
        # to generate personalized recommendations.
        self.user_session_ratings = {}

        self._initialize_database()

    def _initialize_database(self):
        """Populates the system with hardcoded movies as per requirements."""
        # Hardcoded 5 movies per genre
        initial_data = [
            # Action
            ("Mad Max: Fury Road", ["Action", "Sci-Fi"], [4.8, 4.5, 5.0]),
            ("John Wick", ["Action", "Thriller"], [4.6, 4.7, 4.5]),
            ("Die Hard", ["Action", "Thriller"], [4.5, 4.2, 4.8]),
            ("The Dark Knight", ["Action", "Drama"], [5.0, 4.9, 5.0]),
            ("Gladiator", ["Action", "Drama"], [4.7, 4.6, 4.4]),
            
            # Sci-Fi
            ("Inception", ["Sci-Fi", "Thriller"], [4.8, 4.7, 4.9]),
            ("Interstellar", ["Sci-Fi", "Drama"], [4.9, 4.6, 4.8]),
            ("The Matrix", ["Sci-Fi", "Action"], [4.9, 5.0, 4.8]),
            ("Blade Runner 2049", ["Sci-Fi", "Drama"], [4.5, 4.3, 4.6]),
            ("Arrival", ["Sci-Fi", "Drama"], [4.4, 4.2, 4.5]),
            
            # Drama
            ("The Shawshank Redemption", ["Drama", "Crime"], [5.0, 5.0, 4.9]),
            ("The Godfather", ["Drama", "Crime"], [5.0, 4.9, 5.0]),
            ("Forrest Gump", ["Drama", "Romance"], [4.7, 4.6, 4.8]),
            ("Parasite", ["Drama", "Thriller"], [4.9, 4.8, 4.9]),
            ("Schindlers List", ["Drama", "History"], [4.9, 5.0, 4.9]),

            # Horror
            ("The Shining", ["Horror", "Thriller"], [4.5, 4.4, 4.6]),
            ("Hereditary", ["Horror", "Drama"], [4.2, 4.0, 4.3]),
            ("Get Out", ["Horror", "Thriller"], [4.6, 4.5, 4.7]),
            ("The Exorcist", ["Horror", "Thriller"], [4.3, 4.2, 4.5]),
            ("A Quiet Place", ["Horror", "Sci-Fi"], [4.1, 4.0, 4.2]),

            # Comedy
            ("Superbad", ["Comedy", "Teen"], [4.3, 4.1, 4.4]),
            ("The Hangover", ["Comedy", "Crime"], [4.0, 3.9, 4.1]),
            ("Step Brothers", ["Comedy"], [3.8, 4.0, 3.9]),
            ("Monty Python and the Holy Grail", ["Comedy", "Fantasy"], [4.7, 4.6, 4.8]),
            ("Mean Girls", ["Comedy", "Teen"], [4.1, 4.0, 4.2])
        ]

        for title, tags, ratings in initial_data:
            self.movies[title] = {
                'tags': [t.lower() for t in tags], # Store tags in lowercase for case-insensitive search
                'ratings': ratings
            }

    # --- Algorithmic Process: Calculation ---
    def calculate_average(self, ratings_list):
        """Calculates the mean of a list of ratings."""
        if not ratings_list:
            return 0.0
        return sum(ratings_list) / len(ratings_list)

    # --- Operation: Add Movie ---
    def add_movie(self):
        print("\n--- Add a New Movie ---")
        title = input("Enter movie title: ").strip()
        if not title:
            print("Error: Title cannot be empty.")
            return

        if title in self.movies:
            print("Error: Movie already exists in database.")
            return

        tags_input = input("Enter tags (comma separated, e.g., Action, Comedy): ")
        tags = [t.strip().lower() for t in tags_input.split(",") if t.strip()]
        
        if not tags:
            print("Error: You must provide at least one tag.")
            return

        self.movies[title] = {'tags': tags, 'ratings': []}
        print(f"Success: '{title}' added to the database.")

    # --- Operation: Rate Movie ---
    def rate_movie(self):
        print("\n--- Rate a Movie ---")
        title = input("Enter the title of the movie to rate: ").strip()
        
        # Algorithmic Note: Dictionary Lookup
        # We use direct key access which is O(1).
        if title not in self.movies:
            print("Error: Movie not found. Please check spelling or add it first.")
            return

        try:
            rating = float(input("Enter your rating (0.0 to 5.0): "))
            if rating < 0.0 or rating > 5.0:
                print("Error: Rating must be between 0 and 5.")
                return
            
            # Add to global ratings
            self.movies[title]['ratings'].append(rating)
            # Add to user specific session ratings (for recommendations)
            self.user_session_ratings[title] = rating
            
            new_avg = self.calculate_average(self.movies[title]['ratings'])
            print(f"Success: You rated '{title}' a {rating}.")
            print(f"New Average Rating: {new_avg:.2f}")
            
        except ValueError:
            print("Error: Invalid input. Please enter a number.")

    # --- Algorithmic Process: Linear Search ---
    def search_movie(self):
        """
        Demonstrates Linear Search.
        Why this fits: While dictionary lookup is O(1), searching for a partial string 
        (e.g., user types 'Dark' looking for 'Dark Knight') requires iterating through 
        all keys.
        """
        print("\n--- Search Movies ---")
        query = input("Enter search term (title): ").strip().lower()
        
        found = False
        print(f"\nResults for '{query}':")
        print(f"{'Title':<35} | {'Avg Rating':<10} | {'Tags'}")
        print("-" * 70)
        
        for title, data in self.movies.items():
            if query in title.lower():
                avg = self.calculate_average(data['ratings'])
                tags_str = ", ".join([t.title() for t in data['tags']])
                print(f"{title:<35} | {avg:<10.2f} | {tags_str}")
                found = True
        
        if not found:
            print("No movies found matching your query.")

    # --- Recommendation Logic 1: By Genre ---
    def recommend_by_genre(self):
        print("\n--- Recommend by Genre ---")
        genre = input("Enter a genre (e.g., Action, Horror): ").strip().lower()
        
        matches = []
        for title, data in self.movies.items():
            if genre in data['tags']:
                avg = self.calculate_average(data['ratings'])
                matches.append((title, avg))
        
        if not matches:
            print(f"No movies found for genre '{genre}'.")
            return

        # Algorithmic Process: Sorting
        # We sort the results by average rating (descending) to show best movies first.
        # Why: Users usually want to see the "best" movies of a genre, not random ones.
        matches.sort(key=lambda x: x[1], reverse=True)
        
        print(f"\nTop movies in '{genre.title()}':")
        for title, avg in matches[:5]: # Show top 5
            print(f"{avg:.1f} stars - {title}")

    # --- Recommendation Logic 2: Smart Recommendations (User Preferences) ---
    def recommend_smart(self):
        """
        Recommends movies based on high ratings given by the user in this session.
        Algorithm:
        1. Identify 'Favorite Tags' from movies user rated >= 4.5.
        2. Filter database for unrated movies containing those tags.
        3. Score candidates based on number of matching tags and global rating.
        """
        print("\n--- Personal Recommendations ---")
        
        if not self.user_session_ratings:
            print("You haven't rated any movies yet! Rate some movies to get recommendations.")
            return

        # 1. Identify favorite tags
        favorite_tags = set()
        for title, rating in self.user_session_ratings.items():
            if rating >= 4.5:
                for tag in self.movies[title]['tags']:
                    favorite_tags.add(tag)
        
        if not favorite_tags:
            print("You haven't rated any movies highly (>= 4.5) yet.")
            print("We need to know what you LOVE to make smart recommendations.")
            return

        print(f"Based on your high ratings, you seem to like: {', '.join([t.title() for t in favorite_tags])}")

        # 2. Find candidates
        candidates = []
        for title, data in self.movies.items():
            # Skip movies user already rated
            if title in self.user_session_ratings:
                continue
            
            # Check for tag intersection
            movie_tags = set(data['tags'])
            common_tags = movie_tags.intersection(favorite_tags)
            
            if common_tags:
                avg_rating = self.calculate_average(data['ratings'])
                # Simple scoring: Number of matching tags + (Average Rating / 2)
                # This weighs tag relevance heavily but uses quality as a tiebreaker
                score = len(common_tags) + (avg_rating / 2)
                candidates.append((title, score, avg_rating, common_tags))

        # 3. Sort by score
        candidates.sort(key=lambda x: x[1], reverse=True)

        if not candidates:
            print("No new recommendations found matching your preferences.")
        else:
            print("\nRecommended for you:")
            for title, score, avg, tags in candidates[:5]:
                matching_tags_str = ", ".join([t.title() for t in tags])
                print(f"Movie: {title:<30} | Global Rating: {avg:.1f} | Matches: {matching_tags_str}")

    def display_menu(self):
        print("\n" + "="*40)
        print("      PYTHON MOVIE RATING SYSTEM")
        print("="*40)
        print("1. View All Movies")
        print("2. Add a New Movie")
        print("3. Rate a Movie")
        print("4. Search for a Movie")
        print("5. Recommend by Genre")
        print("6. Get Smart Recommendations (Based on your ratings)")
        print("7. Exit")
        print("="*40)

    def run(self):
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-7): ").strip()

            if choice == '1':
                print("\n--- Movie Database ---")
                print(f"{'Title':<35} | {'Avg Rating':<10} | {'Tags'}")
                print("-" * 75)
                for title, data in sorted(self.movies.items()):
                    avg = self.calculate_average(data['ratings'])
                    tags = ", ".join([t.title() for t in data['tags']])
                    print(f"{title:<35} | {avg:<10.2f} | {tags}")
            
            elif choice == '2':
                self.add_movie()
            
            elif choice == '3':
                self.rate_movie()
            
            elif choice == '4':
                self.search_movie()
            
            elif choice == '5':
                self.recommend_by_genre()
            
            elif choice == '6':
                self.recommend_smart()
            
            elif choice == '7':
                print("Exiting system. Goodbye!")
                break
            
            else:
                print("Invalid selection. Please try again.")
            
            # Small pause for better UX in console
            time.sleep(0.5)

if __name__ == "__main__":
    app = MovieRatingSystem()
    app.run()