const address = "https://labs.phaser.io/assets/sprites/dude.png";

function preload() {
}

function create() {
}

const config = {
  type: Phaser.AUTO,
  width: 800,
  height: 600,
  scene: { preload, create },
};

new Phaser.Game(config);
