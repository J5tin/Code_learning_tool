-- Invented songs. duration is in seconds.
CREATE TABLE playlist (id INTEGER, title TEXT, artist TEXT, album TEXT, year INTEGER, duration INTEGER, plays INTEGER);
INSERT INTO playlist VALUES
 (1, 'Slow Train', 'The Lanterns', 'Departures', 1979, 245, 310),
 (2, 'Blue Window', 'Mira Sol', 'Rooms', 2019, 198, 920),
 (3, 'Paper Moon', 'The Lanterns', 'Departures', 1981, 221, 150),
 (4, 'Static', 'Kid Voltage', 'Overload', 2024, 163, 1400),
 (5, 'Garden Song', 'Mira Sol', 'Rooms', 2020, 207, 640),
 (6, 'Undertow', 'Deep End', 'Tides', 1996, 301, 75),
 (7, 'Neon Rain', 'Kid Voltage', 'Overload', 2023, 180, 1100);
