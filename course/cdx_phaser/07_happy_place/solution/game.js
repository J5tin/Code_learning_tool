let player;
let cursors;

function preload() {
  this.load.image("sky", "https://labs.phaser.io/assets/skies/sky4.png");
  this.load.image("star", "https://labs.phaser.io/assets/sprites/star.png");
  this.load.spritesheet("hero", "https://labs.phaser.io/assets/sprites/dude.png", { frameWidth: 32, frameHeight: 48 });
}

function create() {
  this.add.image(400, 300, "sky");
  player = this.add.sprite(400, 500, "hero");
  cursors = this.input.keyboard.createCursorKeys();

  this.input.on("pointerdown", (pointer) => {
    this.add.image(pointer.x, pointer.y, "star");
  });
}

function update() {
  if (cursors.left.isDown) player.x -= 5;
  if (cursors.right.isDown) player.x += 5;
}

const config = {
  type: Phaser.AUTO,
  width: 800,
  height: 600,
  scene: { preload, create, update },
};

new Phaser.Game(config);
