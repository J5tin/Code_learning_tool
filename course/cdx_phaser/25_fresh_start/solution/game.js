let player;
let ground;
let cursors;
let stars;
let score = 0;
let scoreText;
let enemy;
let lives = 3;
let livesText;
let gameOver = false;

function preload() {
  this.load.image("platform", "https://labs.phaser.io/assets/sprites/platform.png");
  this.load.spritesheet("hero", "https://labs.phaser.io/assets/sprites/dude.png", { frameWidth: 32, frameHeight: 48 });
  this.load.image("enemy", "https://labs.phaser.io/assets/sprites/coin.png");
  this.load.image("star", "https://labs.phaser.io/assets/sprites/star.png");
}

function create() {
  ground = this.physics.add.staticGroup();
  ground.create(400, 568, "platform").setScale(2).refreshBody();

  player = this.physics.add.sprite(100, 450, "hero");
  player.setCollideWorldBounds(true);
  this.physics.add.collider(player, ground);
  cursors = this.input.keyboard.createCursorKeys();

  stars = this.physics.add.staticGroup();
  stars.create(300, 500, "star");
  stars.create(400, 500, "star");
  this.physics.add.overlap(player, stars, collect, null, this);

  scoreText = this.add.text(16, 16, "Score: 0", { fontSize: "32px", fill: "#ffffff" });
  livesText = this.add.text(16, 50, "Lives: 3", { fontSize: "32px", fill: "#ffffff" });

  enemy = this.physics.add.sprite(700, 500, "enemy");
  enemy.setVelocityX(-100);
  enemy.setBounce(1, 0);
  enemy.setCollideWorldBounds(true);
  this.physics.add.collider(enemy, ground);
  this.physics.add.overlap(player, enemy, hit, null, this);

  this.input.keyboard.on("keydown-R", () => {
    score = 0;
    lives = 3;
    gameOver = false;
    this.scene.restart();
  });
}

function end(scene, text) {
  gameOver = true;
  scene.physics.pause();
  scene.add.text(400, 300, text, { fontSize: "48px", fill: "#ffffff" }).setOrigin(0.5);
}

function collect(player, star) {
  star.disableBody(true, true);
  score += 10;
  scoreText.setText("Score: " + score);
  if (stars.countActive(true) === 0) {
    end(this, "You Win!");
  }
}

function hit(player) {
  lives -= 1;
  livesText.setText("Lives: " + lives);
  player.setPosition(100, 450);
  if (lives === 0) {
    end(this, "Game Over");
  }
}

function update() {
  if (gameOver) return;

  if (cursors.left.isDown) {
    player.setVelocityX(-160);
  } else if (cursors.right.isDown) {
    player.setVelocityX(160);
  } else {
    player.setVelocityX(0);
  }

  if (cursors.up.isDown && player.body.touching.down) {
    player.setVelocityY(-450);
  }
}

const config = {
  type: Phaser.AUTO,
  width: 800,
  height: 600,
  physics: {
    default: "arcade",
    arcade: { gravity: { y: 500 } },
  },
  scene: { preload, create, update },
};

new Phaser.Game(config);
