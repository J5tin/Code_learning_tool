const mostStreamedSongs = [
  { title: "Blinding Lights", artist: "The Weeknd", streams: 4260 },
  { title: "Shape of You", artist: "Ed Sheeran", streams: 3901 },
  { title: "Someone You Loved", artist: "Lewis Capaldi", streams: 3413 },
];

for (const song of mostStreamedSongs) {
  for (const key in song) {
    console.log(song[key]);
  }
  console.log();
}
