const address = "https://labs.phaser.io/assets/skies/sky4.png";

function preload() {
  this.load.image("sky", address);
}

function create() {
  this.add.image(0, 0, "sky");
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
