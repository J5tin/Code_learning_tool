from functools import reduce

playlist = [('Slow Train', 245), ('Undertow', 301), ('Static', 163), ('Tides', 412), ('Even', 300)]

long_songs = list(filter(lambda song: song[1] >= 300, playlist))
titles = list(map(lambda song: song[0], playlist))
total = reduce(lambda total, song: total + song[1], playlist, 0)

print(long_songs)
print(titles)
print(total)
