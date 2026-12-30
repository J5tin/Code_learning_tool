let player;
let cursors;
let ground;
let stars;
let boss;
let score = 0;
let health = 5;
let gameOver = false;
let label;

function preload() {
  this.load.image("platform", "https://labs.phaser.io/assets/sprites/platform.png");
  this.load.spritesheet("hero", "https://labs.phaser.io/assets/sprites/dude.png", { frameWidth: 32, frameHeight: 48 });
  this.load.image("boss", "https://labs.phaser.io/assets/sprites/coin.png");
  this.load.image("star", "https://labs.phaser.io/assets/sprites/star.png");
}

function create() {
  ground = this.physics.add.staticGroup();
  ground.create(400, 568, "platform").setScale(2).refreshBody();

  player = this.physics.add.sprite(100, 450, "hero");
  player.setCollideWorldBounds(true);
  this.physics.add.collider(player, ground);
  cursors = this.input.keyboard.createCursorKeys();

  boss = this.physics.add.sprite(600, 480, "boss").setScale(3);
  boss.body.allowGravity = false;

  stars = this.physics.add.group();
  this.input.on("pointerdown", () => {
    if (gameOver) return;
    const star = stars.create(player.x, player.y, "star");
    star.body.allowGravity = false;
    star.setVelocityX(400);
  });
  this.physics.add.overlap(boss, stars, hurt);

  label = this.add.text(16, 16, "Boss: 5", { fontSize: "32px", fill: "#ffffff" });
}

function hurt(boss, star) {
  star.disableBody(true, true);
  health -= 0.5;
  label.setText("Boss: " + health);
  if (health === 0) {
    boss.disableBody(true, true);
    gameOver = true;
    label.setText("You Win!");
  }
}

function update() {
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
