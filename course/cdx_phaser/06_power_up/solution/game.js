function preload() {
  this.load.image("star", "https://labs.phaser.io/assets/sprites/star.png");
}

function create() {
  this.input.on("pointerdown", (pointer) => {
    this.add.image(pointer.x, pointer.y, "star").setScale(0.5);
  });
}

const config = {
  type: Phaser.AUTO,
  width: 800,
  height: 600,
  scene: { preload, create },
};

new Phaser.Game(config);
