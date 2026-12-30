CREATE TABLE bffs (
  name TEXT,
  birthday TEXT,
  location TEXT,
  note TEXT
);

INSERT INTO bffs (name, birthday, location, note)
VALUES ('Mei', '2005-03-14', 'Tampines', 'owes me lunch');

INSERT INTO bffs (name, birthday, location, note)
VALUES ('Arjun', '2004-11-02', 'Yishun', 'plays the drums');

INSERT INTO bffs (name, birthday, location, note)
VALUES ('Lena', '2005-08-21', 'Bedok', 'best climber');

SELECT *
FROM bffs;
