let paddleX = 150;
let paddleY = 360;

function setup() {
  createCanvas(400, 400);
}

function draw() {
  background(30);
  if (keyIsDown(65)) {
    paddleX -= 5;
  }
  if (keyIsDown(68)) {
    paddleX += 5;
  }
  rect(paddleX, paddleY, 100, 20);
}
