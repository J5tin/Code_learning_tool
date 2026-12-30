const colors = ["red", "orange", "green", "blue", "purple", "black"];
const position = Math.floor(Math.random() * (colors.length + 1));

document.getElementById("stone").style.backgroundColor = colors[position];
