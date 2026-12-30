-- Invented books and people. One book has no author, and one author has no book.
CREATE TABLE authors (id INTEGER, name TEXT, country TEXT);
INSERT INTO authors VALUES (1, 'Ana Reyes', 'Philippines'), (2, 'Tom Birch', 'Canada'),
 (3, 'Lin Hao', 'Singapore'), (4, 'Ida Holm', 'Norway');
CREATE TABLE books (book_id INTEGER, title TEXT, year INTEGER, author_id INTEGER);
INSERT INTO books VALUES (1, 'Low Tide', 2003, 1), (2, 'The Bridge Keeper', 1998, 2),
 (3, 'Lantern Street', 2015, 3), (4, 'High Tide', 2008, 1), (5, 'Old Riddles', 1901, NULL);
CREATE TABLE students (id INTEGER, name TEXT, grade INTEGER);
INSERT INTO students VALUES (1, 'Priya', 9), (2, 'Marcus', 10), (3, 'Sam', 9);
CREATE TABLE teachers (id INTEGER, name TEXT, subject TEXT);
INSERT INTO teachers VALUES (1, 'Ms Okafor', 'Maths'), (2, 'Mr Lim', 'Art'), (3, 'Sam', 'Music');
