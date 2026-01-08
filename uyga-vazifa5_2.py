import os

movies = {
    "Titanic": 1997,
    "Avatar": 2009,
    "Inception": 2010,
    "Interstellar": 2014
}

for k,v in movies.items():
    if v > 2000:
        print(k, v)