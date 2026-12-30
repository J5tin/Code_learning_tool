let paddle = { x: 150, y: 360, w: 100, h: 20, speed: 6 };
let ball = { x: 200, y: 300, r: 10, xSpeed: 3, ySpeed: -4 };
let bricks = [];

function setup() {
  createCanvas(400, 400);
  for (let i = 0; i < 8; i++) {
    bricks.push({ x: i * 50, y: 40, w: 46, h: 20 });
  }
}

function hits(brick) {
  return ball.x >= brick.x && ball.x <= brick.x + brick.w && ball.y >= brick.y && ball.y <= brick.y + brick.h;
}

function draw() {
  background(30);
  if (keyIsDown(65)) paddle.x -= paddle.speed;
  if (keyIsDown(68)) paddle.x += paddle.speed;

  ball.x += ball.xSpeed;
  ball.y += ball.ySpeed;

  if (ball.x < ball.r || ball.x > width - ball.r) ball.xSpeed *= -1;
  if (ball.y < ball.r) ball.ySpeed *= -1;
  if (ball.y + ball.r >= paddle.y && ball.x >= paddle.x && ball.x <= paddle.x + paddle.w) {
    ball.ySpeed = -Math.abs(ball.ySpeed);
  }

  if (bricks.some(hits)) {
    bricks = bricks.filter((brick) => !hits(brick));
    ball.ySpeed *= -1;
  }

  rect(paddle.x, paddle.y, paddle.w, paddle.h);
  ellipse(ball.x, ball.y, ball.r * 2);
  for (const brick of bricks) {
    rect(brick.x, brick.y, brick.w, brick.h);
  }
}
