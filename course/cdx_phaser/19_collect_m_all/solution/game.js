let player;
let ground;
let cursors;
let stars;

function preload() {
  this.load.image("platform", "https://labs.phaser.io/assets/sprites/platform.png");
  this.load.spritesheet("hero", "https://labs.phaser.io/assets/sprites/dude.png", { frameWidth: 32, frameHeight: 48 });
  this.load.image("star", "https://labs.phaser.io/assets/sprites/star.png");
}

function create() {
  ground = this.physics.add.staticGroup();
  ground.create(400, 568, "platform").setScale(2).refreshBody();

  ground.create(600, 420, "platform");

  player = this.physics.add.sprite(100, 450, "hero");
  player.setCollideWorldBounds(true);
  this.physics.add.collider(player, ground);
  cursors = this.input.keyboard.createCursorKeys();

  stars = this.physics.add.group();
  for (const [x, y] of [[300, 500], [500, 500], [600, 370]]) {
    const star = stars.create(x, y, "star");
    star.body.allowGravity = false;
  }
  this.physics.add.overlap(player, stars, collect);
}

function collect(player, star) {
  star.disableBody(true, true);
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
