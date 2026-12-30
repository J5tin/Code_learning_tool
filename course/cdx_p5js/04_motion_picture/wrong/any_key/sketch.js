let bgColor;

function setup() {
  createCanvas(400, 400);
  bgColor = color(255, 255, 255);
}

function draw() {
  if (keyIsPressed) {
    bgColor = color(random(256), random(256), random(256));
  }
  background(bgColor);
}
