const colors = ["red", "orange", "green", "blue", "purple", "black"];
const position = Math.floor(Math.random() * colors.length);

document.getElementById("stone").style.backgroundColor = colors[position];
