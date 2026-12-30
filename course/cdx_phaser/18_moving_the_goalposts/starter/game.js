let player;
let ground;
let cursors;

function preload() {
  this.load.image("platform", "https://labs.phaser.io/assets/sprites/platform.png");
  this.load.spritesheet("hero", "https://labs.phaser.io/assets/sprites/dude.png", { frameWidth: 32, frameHeight: 48 });
  this.load.image("star", "https://labs.phaser.io/assets/sprites/star.png");
}

function create() {
  ground = this.physics.add.staticGroup();
  ground.create(400, 568, "platform").setScale(2).refreshBody();

  player = this.physics.add.sprite(100, 300, "hero");
  player.setCollideWorldBounds(true);
  this.physics.add.collider(player, ground);
  cursors = this.input.keyboard.createCursorKeys();
}

function update() {
  if (cursors.up.isDown && player.body.touching.down) {
    player.setVelocityY(-330);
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
