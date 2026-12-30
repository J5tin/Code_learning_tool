def write_liked_songs(songs, file_name):
  with open(file_name, 'w') as file:
    file.write('Liked Songs:\n')
    for title, artist in songs.items():
      file.write(f'{title} by {artist}\n')
  print(f'Wrote {len(songs)} songs to {file_name}')

liked_songs = {
  'Ghost': 'Justin Bieber',
  'Mastermind': 'Taylor Swift',
}
write_liked_songs(liked_songs, 'liked_songs.txt')
