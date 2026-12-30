const quotes = [
  "Breathe in. Breathe out.",
  "This too shall pass.",
  "One step at a time.",
  "The sky is still blue behind the clouds.",
];
const colors = ["lightblue", "lavender", "lightgreen", "peachpuff"];

const wrapper = document.getElementById("wrapper");
const quoteText = document.getElementById("quote-text");
const quoteButton = document.getElementById("quote-button");

quoteText.innerText = quotes[0];
quoteButton.addEventListener("click", function () {
  quoteText.innerText = quotes[Math.floor(Math.random() * quotes.length)];
  wrapper.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
});
