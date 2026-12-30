let player;
let cursors;

function preload() {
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
  scene: { preload, create, update },
};

new Phaser.Game(config);
