# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("movies.csv")

# Display first 5 rows
print("Movie Dataset")
print(data.head())

# Average rating
avg_rating = data["Rating"].mean()
print("\nAverage Rating:", avg_rating)

# Highest rated movie
highest = data.loc[data["Rating"].idxmax()]
print("\nHighest Rated Movie:")
print(highest)

# Movies by genre count
genre_count = data["Genre"].value_counts()
print("\nMovies per Genre:")
print(genre_count)

# Plot ratings
plt.bar(data["Movie"], data["Rating"])
plt.xticks(rotation=45)
plt.xlabel("Movies")
plt.ylabel("Ratings")
plt.title("Movie Rating Analysis")
plt.tight_layout()
plt.show()