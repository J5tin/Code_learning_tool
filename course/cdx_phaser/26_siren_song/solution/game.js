const coinAddress = "https://labs.phaser.io/assets/audio/SoundEffects/pickup.wav";
const musicAddress = "https://labs.phaser.io/assets/audio/bodenstaendig_2000_in_rock_4bit.mp3";

let player;
let ground;
let cursors;
let stars;
let score = 0;
let scoreText;

function preload() {
  this.load.image("platform", "https://labs.phaser.io/assets/sprites/platform.png");
  this.load.spritesheet("hero", "https://labs.phaser.io/assets/sprites/dude.png", { frameWidth: 32, frameHeight: 48 });
  this.load.image("star", "https://labs.phaser.io/assets/sprites/star.png");
  this.load.audio("coin", coinAddress);
  this.load.audio("music", musicAddress);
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

  this.sound.play("music", { loop: true, volume: 0.3 });
}

function collect(player, star) {
  star.disableBody(true, true);
  this.sound.play("coin");
  score += 10;
  scoreText.setText("Score: " + score);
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
