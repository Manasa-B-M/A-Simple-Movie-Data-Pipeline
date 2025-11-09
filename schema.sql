PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS movies;
DROP TABLE IF EXISTS ratings;
DROP TABLE IF EXISTS movie_genres;

-- Movies Table
CREATE TABLE IF NOT EXISTS movies (
    movieId INTEGER PRIMARY KEY,
    title TEXT,
    year INTEGER,
    director TEXT,
    writer TEXT,
    actors TEXT,
    language TEXT,
    country TEXT,
    boxoffice INTEGER
);

-- Ratings Table
CREATE TABLE IF NOT EXISTS ratings (
    userId INTEGER,
    movieId INTEGER,
    rating REAL,
    FOREIGN KEY (movieId) REFERENCES movies (movieId)
);

-- Movie Genres Table
CREATE TABLE IF NOT EXISTS movie_genres (
    movieId INTEGER,
    genre TEXT,
    FOREIGN KEY (movieId) REFERENCES movies (movieId)
);
