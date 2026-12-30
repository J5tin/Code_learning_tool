const player = 2;
const computer = Math.floor(Math.random() * 3);

if (player === computer) {
  console.log("Draw");
} else if (player === 0 && computer === 2
    || player === 1 && computer === 0
    || player === 2 && computer === 1) {
  console.log("The player won!");
} else {
  console.log("The computer won!");
}
