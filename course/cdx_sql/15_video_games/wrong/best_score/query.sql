SELECT title, year, MAX(players)
FROM games;

SELECT language, COUNT(*)
FROM games
GROUP BY language;

SELECT genre, MAX(metascore)
FROM games
GROUP BY genre;
