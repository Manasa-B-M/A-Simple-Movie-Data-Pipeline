--  Which movie has the highest average rating?

SELECT 
    m.title,
    ROUND(AVG(r.rating), 2) AS avg_rating
FROM ratings r
JOIN movies m ON r.movieId = m.movieId
GROUP BY m.movieId
ORDER BY avg_rating DESC
LIMIT 1;


-- What are the top 5 movie genres that have the highest average rating?

SELECT 
    g.genre,
    ROUND(AVG(r.rating), 2) AS avg_rating
FROM ratings r
JOIN movie_genres g ON r.movieId = g.movieId
GROUP BY g.genre
ORDER BY avg_rating DESC
LIMIT 5;

--  Who is the director with the most movies in this dataset?

SELECT 
    m.director,
    COUNT(m.movieId) AS movie_count
FROM movies m
GROUP BY m.director
ORDER BY movie_count DESC
LIMIT 1;

--  What is the average rating of movies released each year?
SELECT 
    m.year,
    ROUND(AVG(r.rating), 2) AS avg_rating
FROM ratings r
JOIN movies m ON r.movieId = m.movieId
GROUP BY m.year
ORDER BY m.year;
