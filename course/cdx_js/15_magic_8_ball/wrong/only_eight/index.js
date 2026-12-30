const question = "Will I pass?";
const n = Math.floor(Math.random() * 8) + 1;
let answer = "";

if (n === 1) {
  answer = "Yes - definitely";
} else if (n === 2) {
  answer = "It is decidedly so";
} else if (n === 3) {
  answer = "Without a doubt";
} else if (n === 4) {
  answer = "Reply hazy, try again";
} else if (n === 5) {
  answer = "Ask again later";
} else if (n === 6) {
  answer = "Better not tell you now";
} else if (n === 7) {
  answer = "My sources say no";
} else if (n === 8) {
  answer = "Outlook not so good";
} else {
  answer = "Very doubtful";
}

console.log("Question: " + question);
console.log("Answer: " + answer);
