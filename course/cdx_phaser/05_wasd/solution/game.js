let player;
let cursors;

function preload() {
  this.load.image("star", "https://labs.phaser.io/assets/sprites/star.png");
}

function create() {
  player = this.add.image(400, 300, "star");
  cursors = this.input.keyboard.createCursorKeys();
}

function update() {
  if (cursors.left.isDown) player.x -= 3;
  if (cursors.right.isDown) player.x += 3;
  if (cursors.up.isDown) player.y -= 3;
  if (cursors.down.isDown) player.y += 3;
}

const config = {
  type: Phaser.AUTO,
  width: 800,
  height: 600,
  scene: { preload, create, update },
};

new Phaser.Game(config);
