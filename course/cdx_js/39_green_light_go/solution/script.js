let turn = 0;

function changeLight() {
  const red = document.getElementById("red");
  const yellow = document.getElementById("yellow");
  const green = document.getElementById("green");

  red.style.backgroundColor = "";
  yellow.style.backgroundColor = "";
  green.style.backgroundColor = "";

  if (turn === 0) {
    red.style.backgroundColor = "red";
  } else if (turn === 1) {
    yellow.style.backgroundColor = "yellow";
  } else {
    green.style.backgroundColor = "green";
  }
  turn = (turn + 1) % 3;
}
