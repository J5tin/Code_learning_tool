let paddle = { x: 150, y: 360, w: 100, h: 20, speed: 6 };
let ball = { x: 200, y: 300, r: 10, xSpeed: 3, ySpeed: -4 };
let bricks = [];

function setup() {
  createCanvas(400, 400);
  for (let i = 0; i < 8; i++) {
    bricks.push({ x: i * 50, y: 40, w: 46, h: 20 });
  }
}

function draw() {
  background(30);
  if (keyIsDown(65)) paddle.x -= paddle.speed;
  if (keyIsDown(68)) paddle.x += paddle.speed;

  // Write your code here

  rect(paddle.x, paddle.y, paddle.w, paddle.h);
  ellipse(ball.x, ball.y, ball.r * 2);
  for (const brick of bricks) {
    rect(brick.x, brick.y, brick.w, brick.h);
  }
}
