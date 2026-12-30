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
}

function update() {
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
