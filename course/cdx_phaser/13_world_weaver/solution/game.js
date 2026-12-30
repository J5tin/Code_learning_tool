let casting = false;
let player;
let cursors;

function preload() {
  this.load.spritesheet("hero", "https://labs.phaser.io/assets/sprites/dude.png", { frameWidth: 32, frameHeight: 48 });
  this.load.image("star", "https://labs.phaser.io/assets/sprites/star.png");
}

function create() {
  player = this.add.sprite(400, 300, "hero", 4);
  cursors = this.input.keyboard.createCursorKeys();
}

function update() {
  const pressed = Phaser.Input.Keyboard.JustDown(cursors.space);
  if (casting) return;

  if (pressed) {
    casting = true;
    this.add.image(player.x, player.y, "star");
    this.time.delayedCall(500, () => {
      casting = false;
    });
    return;
  }

  if (cursors.left.isDown) player.x -= 3;
  if (cursors.right.isDown) player.x += 3;
}

const config = {
  type: Phaser.AUTO,
  width: 800,
  height: 600,
  scene: { preload, create, update },
};

new Phaser.Game(config);
