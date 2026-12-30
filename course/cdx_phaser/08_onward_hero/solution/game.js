const address = "https://labs.phaser.io/assets/sprites/dude.png";

function preload() {
  this.load.spritesheet("hero", address, { frameWidth: 32, frameHeight: 48 });
}

function create() {
  this.anims.create({
    key: "walk-right",
    frames: this.anims.generateFrameNumbers("hero", { start: 5, end: 8 }),
    frameRate: 10,
    repeat: -1,
  });

  const hero = this.add.sprite(400, 300, "hero");
  hero.play("walk-right");
}

const config = {
  type: Phaser.AUTO,
  width: 800,
  height: 600,
  scene: { preload, create },
};

new Phaser.Game(config);
