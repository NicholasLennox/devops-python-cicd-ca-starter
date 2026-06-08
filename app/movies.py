from flask import Blueprint, jsonify

movies_bp = Blueprint("movies", __name__)

MOVIES = [
    {"id": 1, "title": "Inception", "director": "Christopher Nolan", "release_year": 2010, "genre": "Sci-Fi", "rating": 8.8},
    {"id": 2, "title": "The Godfather", "director": "Francis Ford Coppola", "release_year": 1972, "genre": "Crime", "rating": 9.2},
    {"id": 3, "title": "Parasite", "director": "Bong Joon-ho", "release_year": 2019, "genre": "Thriller", "rating": 8.5},
    {"id": 4, "title": "Interstellar", "director": "Christopher Nolan", "release_year": 2014, "genre": "Sci-Fi", "rating": 8.6},
    {"id": 5, "title": "Spirited Away", "director": "Hayao Miyazaki", "release_year": 2001, "genre": "Animation", "rating": 8.6},
]


# TODO: implement GET /movies
# return the full list of movies


# TODO: implement GET /movies/<id>
# return a single movie by its id
# return 404 if the movie is not found