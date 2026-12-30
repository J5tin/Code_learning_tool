let current = "idle";
let player;
let cursors;

function preload() {
  this.load.spritesheet("hero", "https://labs.phaser.io/assets/sprites/dude.png", { frameWidth: 32, frameHeight: 48 });
}

const states = {
  idle: {
    enter() {
      player.anims.stop();
    },
    update() {
      if (cursors.left.isDown || cursors.right.isDown) return "walk";
      return "walk";
    },
  },
  walk: {
    enter() {
      player.anims.play("walk-right");
    },
    update() {
      if (cursors.left.isDown) {
        player.x -= 3;
        return "walk";
      }
      if (cursors.right.isDown) {
        player.x += 3;
        return "walk";
      }
      return "idle";
    },
  },
};

function create() {
  this.anims.create({
    key: "walk-left",
    frames: this.anims.generateFrameNumbers("hero", { start: 0, end: 3 }),
    frameRate: 10,
    repeat: -1,
  });
  this.anims.create({
    key: "walk-right",
    frames: this.anims.generateFrameNumbers("hero", { start: 5, end: 8 }),
    frameRate: 10,
    repeat: -1,
  });

  player = this.add.sprite(400, 300, "hero", 4);
  cursors = this.input.keyboard.createCursorKeys();
}

function update() {
  const next = states[current].update();
  if (next !== current) {
    current = next;
    states[current].enter();
  }
}

const config = {
  type: Phaser.AUTO,
  width: 800,
  height: 600,
  scene: { preload, create, update },
};

new Phaser.Game(config);
