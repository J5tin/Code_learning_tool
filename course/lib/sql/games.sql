-- Invented games.
CREATE TABLE games (id INTEGER, title TEXT, year INTEGER, genre TEXT, language TEXT, players INTEGER, metascore INTEGER);
INSERT INTO games VALUES
 (1, 'Cave Runner', 2011, 'Sandbox', 'Java', 600, 93),
 (2, 'Laser League', 2004, 'Shooter', 'C++', 120, 96),
 (3, 'Tiny Farm', 2016, 'Simulation', 'C#', 41, 89),
 (4, 'Star Traders', 2013, 'Simulation', 'C++', 27, 77),
 (5, 'Rune Valley', 2001, 'RPG', 'Java', 300, 70),
 (6, 'Moon Knight', 2017, 'RPG', 'C#', 15, 90),
 (7, 'Block Party', 2006, 'Sandbox', 'Lua', 380, 72);
