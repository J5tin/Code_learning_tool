const dnaPieces = ["A", "C", "G", "T"];
const myDNA = [];

for (let i = 0; i < 24; i++) {
  let piece = "";
  for (let j = 0; j < 3; j++) {
    piece += dnaPieces[Math.floor(Math.random() * dnaPieces.length)];
  }
  myDNA.push(piece);
}

console.log(myDNA);
