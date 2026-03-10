import pandas as pd
import numpy as np




movies = pd.read_csv("movies.csv")
ratings = pd.read_csv("ratings.csv")



data = pd.merge(ratings, movies, on="movieId")


print(data.head())


movie_matrix = data.pivot_table(index="userId", columns="title", values="rating")




ratings_count = data.groupby("title")["rating"].count()

print("\nMovie Recommendation System Ready!")

def recommend_movies(movie_name):

    if movie_name not in movie_matrix.columns:
        print("\nMovie not found.")
        print("\nHere are some available movies:\n")

        for movie in movie_matrix.columns[:10]:
            print(movie)

        return

    movie_ratings = movie_matrix[movie_name]

    similar_movies = movie_matrix.corrwith(movie_ratings)

    corr_movies = pd.DataFrame(similar_movies, columns=["Correlation"])
    corr_movies.dropna(inplace=True)

    corr_movies["num_ratings"] = ratings_count

    recommendations = corr_movies[corr_movies["num_ratings"] > 50]

    recommendations = recommendations.sort_values("Correlation", ascending=False)

    print("\nTop Recommended Movies:\n")

    print(recommendations.head(10))



while True:

    movie_name = input("\nEnter a movie name (or type 'exit'): ")

    if movie_name.lower() == "exit":
        print("Exiting Recommendation System.")
        break

    recommend_movies(movie_name)