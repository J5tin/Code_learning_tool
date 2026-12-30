let player;
let cursors;

function preload() {
  this.load.image("sky", "https://labs.phaser.io/assets/skies/sky4.png");
  this.load.image("star", "https://labs.phaser.io/assets/sprites/star.png");
  this.load.spritesheet("hero", "https://labs.phaser.io/assets/sprites/dude.png", { frameWidth: 32, frameHeight: 48 });
}

function create() {
}

function update() {
}

const config = {
  type: Phaser.AUTO,
  width: 800,
  height: 600,
  scene: { preload, create, update },
};

new Phaser.Game(config);
