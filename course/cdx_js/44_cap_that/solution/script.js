const memes = ["cat.png", "frog.png", "kermit.png", "dog.png"];
const captions = [
  "When the code works and you do not know why",
  "Voted most likely to forget a semicolon",
  "Me, reading my code from last week",
];

const button = document.getElementById("generator-button");
const randomMeme = document.getElementById("random-meme");
const randomCaption = document.getElementById("random-caption");

button.addEventListener("click", function () {
  randomMeme.src = memes[Math.floor(Math.random() * memes.length)];
  randomCaption.innerText = captions[Math.floor(Math.random() * captions.length)];
});
