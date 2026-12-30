// Runs a p5.js sketch or a Phaser game without a screen, with stand-ins for both libraries, and
// tries the checks of the task.   node game.js FILE REQUEST   prints {"message", "logged"}
const fs = require("fs");
const util = require("util");
const vm = require("vm");

const [file, request] = process.argv.slice(2);
const { checks, library, sizes } = JSON.parse(fs.readFileSync(request, "utf8"));
const logged = [];
const world = { console: { log: (...parts) => logged.push(util.format(...parts)) }, Math: Object.create(Math) };
world.window = world;
// What the checks use. Apart from the learner's own names, so that neither can hide the other.
const T = { logged };
world.T = T;

function finish(message) {
  fs.writeSync(1, JSON.stringify({ message, logged }));
  process.exit(0);
}
const unknown = (thing, name) => new Proxy(thing, {
  get(target, key) {
    if (key in target || typeof key === "symbol" || key === "then" || key === "toJSON") return target[key];
    if (target.free_ || typeof target[key] !== "undefined") return target[key];
    throw new Error(`this checker does not know ${name}.${key}`);
  },
});

// ------------------------------------------------------------------ p5.js

function p5() {
  const held = new Set();
  let style, looping = true, draws = 0;
  let move = { x: 0, y: 0, by: 1 }, modes = { ellipse: "center", rect: "corner" };
  const saved = [];
  // Where a shape really is: ellipses by their middle and rectangles by their corner, as without a mode.
  const placed = (shape, at) => {
    const [x, y, w, h = w, ...rest] = at;
    const mode = shape === "ellipse" ? modes.ellipse : shape === "rect" ? modes.rect : "";
    const size = mode === "radius" ? 2 : 1;
    const left = mode === "corner" ? x : x - (w * size) / 2, top = mode === "corner" ? y : y - (h * size) / 2;
    const to = (a, b) => [move.x + a * move.by, move.y + b * move.by];
    if (shape === "ellipse") return [...to(left + (w * size) / 2, top + (h * size) / 2), w * size * move.by, ...at.slice(3).map((n) => n * size * move.by)];
    if (shape === "rect") return [...to(left, top), w * size * move.by, h * size * move.by, ...rest];
    return typeof x === "number" ? [...to(x, y), ...at.slice(2)] : at;
  };
  const codes = { a: 65, d: 68, w: 87, s: 83, r: 82, " ": 32, ArrowLeft: 37, ArrowUp: 38, ArrowRight: 39, ArrowDown: 40 };
  const paint = (...c) => {
    if (c.length === 1 && c[0]?.levels) return c[0].levels.slice(0, 3).join();
    if (c.length === 1 && /^#([\da-f]{3}|[\da-f]{6})$/i.test(c[0])) {
      const hex = c[0].length === 4 ? c[0].replace(/[^#]/g, "$&$&") : c[0];
      return [1, 3, 5].map((at) => parseInt(hex.slice(at, at + 2), 16)).join();
    }
    if (c.length === 1 && typeof c[0] === "string") return c[0].toLowerCase();
    return (c.length < 3 ? [c[0], c[0], c[0]] : c.slice(0, 3)).join();
  };
  Object.assign(T, { drawn: [], back: null, size: null });
  const library_ = {
    width: 100, height: 100, frameCount: 0, mouseX: 0, mouseY: 0, key: "",
    keyCode: 0, keyIsPressed: false, mouseIsPressed: false, PI: Math.PI, TWO_PI: 2 * Math.PI, CENTER: "center",
    LEFT: "left", RIGHT: "right", TOP: "top", BOTTOM: "bottom", CORNER: "corner", RADIUS: "radius",
    LEFT_ARROW: 37, UP_ARROW: 38, RIGHT_ARROW: 39, DOWN_ARROW: 40, BOLD: "bold",
    createCanvas(w, h) { T.size = [w, h]; world.width = w; world.height = h; return { parent() {} }; },
    background: (...c) => {
      const see = c.length === 4 ? c[3] / 255 : c.length === 2 ? c[1] / 255 : c.length === 1 && c[0]?.levels ? c[0].levels[3] / 255 : 1;
      const under = (T.back ?? "255,255,255").split(","), over = paint(...c).split(",");
      T.back = see >= 1 ? over.join() : over.map((n, i) => Math.round(n * see + under[i] * (1 - see))).join();
      if (see > 0.05) T.drawn.length = 0;
    },
    color: (...c) => ({ levels: c.length < 3 ? [c[0], c[0], c[0], c[1] ?? 255] : [...c.slice(0, 3), c[3] ?? 255], toString() { return `rgba(${this.levels.slice(0, 3)},1)`; } }),
    red: (c) => c.levels[0], green: (c) => c.levels[1], blue: (c) => c.levels[2],
    fill: (...c) => { style.fill = paint(...c); }, noFill: () => { style.fill = null; },
    stroke: (...c) => { style.stroke = paint(...c); }, noStroke: () => { style.stroke = null; },
    strokeWeight: (w) => { style.weight = w; },
    random(a, b) {
      if (Array.isArray(a)) return a[Math.floor(Math.random() * a.length)];
      if (a === undefined) return Math.random();
      return b === undefined ? Math.random() * a : a + Math.random() * (b - a);
    },
    keyIsDown: (code) => held.has(code), noLoop: () => { looping = false; }, loop: () => { looping = true; },
    dist: (a, b, c, d) => Math.hypot(a - c, b - d), constrain: (n, a, b) => Math.min(b, Math.max(a, n)),
    map: (n, a, b, c, d) => c + ((n - a) / (b - a)) * (d - c),
    ellipseMode: (mode) => { modes.ellipse = mode; }, rectMode: (mode) => { modes.rect = mode; },
    translate: (x, y) => { move.x += x * move.by; move.y += y * move.by; }, scale: (by) => { move.by *= by; },
    push: () => { saved.push([{ ...style }, { ...move }, { ...modes }]); },
    pop: () => { if (saved.length) [style, move, modes] = saved.pop(); },
  };
  for (const name of ["abs", "min", "max", "floor", "ceil", "round", "sqrt", "sin", "cos", "pow"]) library_[name] = Math[name];
  for (const name of ["textSize", "textAlign", "textStyle", "textFont", "frameRate",
    "noCursor", "cursor", "smooth", "strokeCap", "strokeJoin", "clear"]) library_[name] = () => {};
  for (const shape of ["rect", "square", "ellipse", "circle", "line", "triangle", "point", "arc", "quad", "text"])
    library_[shape] = (...at) => {
      const kind = shape === "circle" ? "ellipse" : shape === "square" ? "rect" : shape;
      T.drawn.push({ shape: kind, at: placed(kind, at), ...style });
    };
  T.names = library_;
  // p5.js finds setup, draw and the others on window, where only function and var put them.
  const call = (name) => { if (typeof world[name] === "function") world[name](); };
  T.frames = (n = 1) => {
    for (let i = 0; i < n && (looping || !draws); i++) {
      draws++;
      world.frameCount++;
      Object.assign(move, { x: 0, y: 0, by: 1 });
      call("draw");
    }
    return true;
  };
  T.press = (key) => {
    const code = codes[key];
    held.add(code);
    Object.assign(world, { key, keyCode: code, keyIsPressed: true });
    call("keyPressed");
    return true;
  };
  T.release = (key) => { held.delete(codes[key]); world.keyIsPressed = held.size > 0; call("keyReleased"); return true; };
  T.mouse = (x, y, down = false) => {
    Object.assign(world, { mouseX: x, mouseY: y, mouseIsPressed: down });
    if (down) call("mousePressed");
    return true;
  };
  return {
    start() {
      style = { fill: "255,255,255", stroke: "0,0,0", weight: 1 };
      for (const name of ["setup", "draw"]) if (typeof world[name] !== "function" && vm.runInContext(`typeof ${name} === "function"`, world))
        throw new Error(`write  function ${name}() { ... }  p5.js does not find ${name} if it is made with const or let`);
      if (typeof world.setup !== "function") throw new Error("there is no function setup");
      for (const [name, thing] of Object.entries(library_)) if (!(name in world)) world[name] = thing;
      call("setup");
    },
  };
}

// ----------------------------------------------------------------- Phaser

function phaser() {
  let config, scene, time = 0;
  const things = [], loaded = {}, listeners = {}, pairs = [], sounds = [], later = [], animations = {};
  const keys = {};
  const keyOf = (name) => (keys[name.toLowerCase()] ??= { isDown: false, isUp: true, just: false });
  const gravity = () => config.physics?.arcade?.gravity?.y ?? 0;

  function make(kind, x, y, key, more = {}) {
    if (key !== undefined && !(key in loaded)) throw new Error(`nothing was loaded under the name "${key}"`);
    const [w, h] = sizes[key] ?? { platform: [400, 32], star: [24, 22], hero: [32, 48], sky: [800, 600] }[key] ?? [32, 32];
    const self = {
      kind, x, y, visible: true, active: true, scaleX: 1, scaleY: 1, angle: 0, tint: null, w, h, depth: 0, alpha: 1,
      texture: { key }, flipX: false, playing: null, frameNumber: 0, direction: undefined, text: undefined, style: undefined,
      get displayWidth() { return w * Math.abs(self.scaleX); }, get displayHeight() { return h * Math.abs(self.scaleY); },
      setScale(a, b = a) { self.scaleX = a; self.scaleY = b; return self; },
      setDisplaySize(a, b) { self.scaleX = a / w; self.scaleY = b / h; return self; },
      setPosition(a, b) { self.x = a; self.y = b; return self; },
      setX(a) { self.x = a; return self; }, setY(a) { self.y = a; return self; },
      originX: kind === "text" ? 0 : 0.5, originY: kind === "text" ? 0 : 0.5,
      setOrigin(a = 0.5, b = a) { self.originX = a; self.originY = b; return self; }, setDepth(d) { self.depth = d; return self; }, setAlpha(a) { self.alpha = a; return self; },
      setScrollFactor() { return self; }, setInteractive() { return self; },
      setVisible(v) { self.visible = v; return self; }, setActive(v) { self.active = v; return self; },
      setTint(t) { self.tint = t; return self; }, clearTint() { self.tint = null; return self; },
      setAngle(a) { self.angle = a; return self; }, setFlipX(f) { self.flipX = f; return self; },
      setFrame(f) { self.frameNumber = f; return self; }, setTexture(k) { self.texture.key = k; return self; },
      setText(t) { self.text = String(t); return self; }, setName(n) { self.name = n; return self; },
      setData(k, v) { (self.data_ ??= {})[k] = v; return self; }, getData: (k) => self.data_?.[k],
      on() { return self; }, once() { return self; }, free_: true,
      destroy() { self.active = false; self.visible = false; if (self.body) self.body.enable = false; self.gone = true; },
      ...more,
    };
    const play = (name, keep) => {
      if (!(name in animations)) throw new Error(`there is no animation called "${name}"`);
      if (!(keep && self.playing === name)) self.playing = name;
      return self;
    };
    self.play = play;
    self.anims = unknown({ play, stop() { self.playing = null; return self; }, get isPlaying() { return self.playing !== null; },
      get currentAnim() { return self.playing && { key: self.playing }; } }, "anims");
    things.push(self);
    return self;
  }

  function physical(self, still) {
    const v = { x: 0, y: 0 };
    self.body = unknown({
      velocity: v, still, enable: true, allowGravity: !still, immovable: still, bounce: { x: 0, y: 0 }, bounds: false,
      touching: { up: false, down: false, left: false, right: false, none: true },
      blocked: { up: false, down: false, left: false, right: false, none: true },
      onFloor() { return self.body.blocked.down || self.body.touching.down; },
      setSize() { return self.body; }, setOffset() { return self.body; },
      setAllowGravity(a) { self.body.allowGravity = a; return self.body; }, setVelocityX(x) { v.x = x; }, setVelocityY(y) { v.y = y; },
      setVelocity(x, y = x) { v.x = x; v.y = y; }, setImmovable(i = true) { self.body.immovable = i; }, reset(x, y) { self.x = x; self.y = y; v.x = v.y = 0; },
      setCollideWorldBounds(b = true) { self.body.bounds = b; },
    }, "body");
    return Object.assign(self, {
      setVelocity(x, y = x) { v.x = x; v.y = y; return self; }, setVelocityX(x) { v.x = x; return self; },
      setVelocityY(y) { v.y = y; return self; }, setBounce(x, y = x) { self.body.bounce = { x, y }; return self; },
      setBounceX(x) { self.body.bounce.x = x; return self; }, setBounceY(y) { self.body.bounce.y = y; return self; },
      setCollideWorldBounds(b = true) { self.body.bounds = b; return self; },
      setImmovable(b = true) { self.body.immovable = b; return self; }, setGravityY() { return self; }, setSize() { return self; }, setOffset() { return self; },
      refreshBody() { return self; },
      disableBody(off, hide) { self.body.enable = false; if (off) self.active = false; if (hide) self.visible = false; return self; },
      enableBody(reset, x, y, on, seen) {
        self.body.enable = true;
        if (reset) { self.x = x; self.y = y; v.x = v.y = 0; }
        if (on) self.active = true;
        if (seen) self.visible = true;
        return self;
      },
    });
  }

  function group(still, options) {
    const list = [];
    const self = {
      list, create(x, y, key) { const one = physical(make("sprite", x, y, key), still); list.push(one); return one; },
      add(one) { if (!one.body) physical(one, still); list.push(one); return self; }, getChildren: () => list,
      countActive: (on = true) => list.filter((one) => one.active === on).length, getLength: () => list.length,
      clear() { list.forEach((one) => one.destroy()); list.length = 0; },
      children: { iterate(f) { list.slice().forEach((one) => f(one)); }, each(f) { list.slice().forEach((one) => f(one)); }, get entries() { return list; }, get size() { return list.length; } },
      setVelocityX(x) { list.forEach((one) => one.setVelocityX(x)); }, refresh() {},
    };
    if (options?.key) for (let i = 0; i <= (options.repeat ?? 0); i++)
      self.create((options.setXY?.x ?? 0) + i * (options.setXY?.stepX ?? 0), (options.setXY?.y ?? 0) + i * (options.setXY?.stepY ?? 0), options.key);
    return unknown(self, "group");
  }

  function begin() {
    things.length = pairs.length = later.length = 0;
    for (const name of Object.keys(listeners)) delete listeners[name];
    T.paused = false;
    const cursorKeys = () => Object.fromEntries(["left", "right", "up", "down", "space", "shift"].map((name) => [name, keyOf(name)]));
    const pair = (hit) => (a, b, f, check, context) => { const one = { a, b, f, check, hit, context, active: true, destroy() { one.active = false; } }; pairs.push(one); return one; };
    const load = (kind) => (name, address, extra) => { loaded[name] = { kind, address, ...extra }; };
    const own = {
      sys: { game: { config }, settings: {} }, game: { config }, scale: { width: config.width, height: config.height },
      cameras: { main: { width: config.width, height: config.height, centerX: config.width / 2, centerY: config.height / 2, startFollow() {}, setBounds() {}, setBackgroundColor() {}, shake() {} } },
      load: unknown({ image: load("image"), audio: load("audio"), spritesheet: load("sheet"), setBaseURL() {} }, "this.load"),
      add: unknown({
        image: (x, y, key) => make("image", x, y, key), sprite: (x, y, key) => make("sprite", x, y, key),
        text: (x, y, text, style) => make("text", x, y, undefined, { text: String(text), style }),
        rectangle: (x, y, w, h, color) => make("rectangle", x, y, undefined, { w, h, color }),
        circle: (x, y, r, color) => make("circle", x, y, undefined, { r, color }),
      }, "this.add"),
      anims: unknown({
        create: (a) => { animations[a.key] = a; return a; }, exists: (k) => k in animations,
        generateFrameNumbers: (key, { start = 0, end, frames }) => {
          if (loaded[key]?.kind !== "sheet") throw new Error(`"${key}" was not loaded as a spritesheet`);
          return frames ?? Array.from({ length: end - start + 1 }, (_, i) => start + i);
        },
      }, "this.anims"),
      input: unknown({
        on: (name, f, context) => { (listeners[name] ??= []).push([f, context]); },
        keyboard: unknown({
          createCursorKeys: cursorKeys, addKey: (k) => keyOf(String(k)),
          addKeys: (names) => (typeof names === "string" ? Object.fromEntries(names.split(",").map((n) => [n.trim(), keyOf(n.trim())]))
            : Object.fromEntries(Object.entries(names).map(([n, k]) => [n, keyOf(String(k))]))),
          on: (name, f, context) => { (listeners[name] ??= []).push([f, context]); },
          once: (name, f, context) => { (listeners[name] ??= []).push([f, context, true]); },
        }, "this.input.keyboard"),
      }, "this.input"),
      physics: unknown({
        add: unknown({
          sprite: (x, y, key) => physical(make("sprite", x, y, key), false), image: (x, y, key) => physical(make("image", x, y, key), false),
          staticSprite: (x, y, key) => physical(make("sprite", x, y, key), true), staticImage: (x, y, key) => physical(make("image", x, y, key), true),
          staticGroup: (o) => group(true, o), group: (o) => group(false, o), collider: pair(true), overlap: pair(false),
          existing: (one, still = false) => physical(one, still),
        }, "this.physics.add"),
        pause() { T.paused = true; }, resume() { T.paused = false; }, world: { setBounds() {} },
      }, "this.physics"),
      sound: unknown({
        add: (name, options = {}) => {
          if (loaded[name]?.kind !== "audio") throw new Error(`no sound was loaded under the name "${name}"`);
          return unknown({ play(o = {}) { sounds.push({ name, ...options, ...o }); }, stop() { sounds.push({ name, stopped: true }); }, setVolume() {}, pause() {} }, "sound");
        },
        play: (name, options = {}) => {
          if (loaded[name]?.kind !== "audio") throw new Error(`no sound was loaded under the name "${name}"`);
          sounds.push({ name, ...options });
        },
        stopAll() { sounds.push({ stopped: true }); },
      }, "this.sound"),
      time: unknown({
        delayedCall: (ms, f, args = [], context) => { const timer = {}; later.push({ at: time + ms, f: () => f.apply(context ?? timer, args) }); return timer; },
        addEvent: ({ delay, callback, callbackScope, loop }) => { later.push({ at: time + delay, every: loop ? delay : 0, f: () => callback.call(callbackScope ?? {}) }); },
        get now() { return time; },
      }, "this.time"),
      tweens: unknown({ add: (tween) => { T.tweens.push(tween); return tween; } }, "this.tweens"),
      scene: unknown({ restart() { T.restarts++; scene.again = true; }, pause() { T.paused = true; }, start() { T.restarts++; scene.again = true; } }, "this.scene"),
    };
    scene = Object.assign(typeof config.scene === "function" ? new config.scene() : {}, own);
    const parts = Array.isArray(config.scene) ? config.scene[0] : config.scene;
    for (const name of ["init", "preload", "create"]) (scene[name] ?? parts?.[name])?.call(scene);
    scene.each = scene.update ?? parts?.update;
  }

  const members = (what) => (what.getChildren ? what.getChildren() : [what]).filter((one) => one.body && one.body.enable);
  function step() {
    time += 1000 / 60;
    for (const item of later.slice()) if (item.at <= time) {
      if (item.every) item.at += item.every; else later.splice(later.indexOf(item), 1);
      item.f();
    }
    if (!T.paused) {
      for (const one of things) {
        const body = one.body;
        if (!body || !body.enable) continue;
        for (const side of ["touching", "blocked"]) Object.assign(body[side], { up: false, down: false, left: false, right: false, none: true });
        if (body.still) continue;
        if (body.allowGravity) body.velocity.y += gravity() / 60;
        one.x += body.velocity.x / 60;
        one.y += body.velocity.y / 60;
        if (body.bounds) for (const [axis, size, low, high, room] of [["x", one.displayWidth, "left", "right", config.width], ["y", one.displayHeight, "up", "down", config.height]]) {
          const half = size / 2;
          const side = one[axis] < half ? low : one[axis] > room - half ? high : "";
          if (side) { one[axis] = side === low ? half : room - half; body.blocked[side] = true; body.velocity[axis] *= -body.bounce[axis]; }
        }
      }
      for (const pair of pairs.slice()) {
        // Phaser hands over a single thing first and the member of a group second, whatever the order.
        const turned = pair.a.getChildren && !pair.b.getChildren;
        const [a, b] = turned ? [pair.b, pair.a] : [pair.a, pair.b];
        const { f, check, hit, context, active } = pair;
        for (const one of active ? members(a) : []) for (const two of members(b)) {
        if (one === two || !one.body.enable || !two.body.enable) continue;
        const dx = two.x - one.x, dy = two.y - one.y;
        const px = (one.displayWidth + two.displayWidth) / 2 - Math.abs(dx), py = (one.displayHeight + two.displayHeight) / 2 - Math.abs(dy);
        if (px < 0 || py < 0) continue;
        if (check && !check.call(context ?? f, one, two)) continue;
        if (hit) {
          const axis = px < py ? "x" : "y", deep = Math.min(px, py), sign = (axis === "x" ? dx : dy) >= 0 ? 1 : -1;
          const names = axis === "x" ? ["left", "right"] : ["up", "down"];
          const free = [one, two].filter((t) => !t.body.immovable);
          for (const t of free) {
            const way = t === one ? sign : -sign;
            t[axis] -= (way * deep) / free.length;
            if (t.body.velocity[axis] * way > 0) t.body.velocity[axis] *= -t.body.bounce[axis];
          }
          Object.assign(one.body.touching, { [names[sign > 0 ? 1 : 0]]: true, none: false });
          Object.assign(two.body.touching, { [names[sign > 0 ? 0 : 1]]: true, none: false });
          if (two.body.still) Object.assign(one.body.blocked, { [names[sign > 0 ? 1 : 0]]: true, none: false });
          if (one.body.still) Object.assign(two.body.blocked, { [names[sign > 0 ? 0 : 1]]: true, none: false });
        }
        // Without a context, this is not the scene in Phaser either.
        f?.call(context ?? f, one, two);
      }
      }
    }
    scene.each?.call(scene, time, 1000 / 60);
    if (scene.again) begin();
  }

  const settings = {};
  const Game = function (given) {
    if (!given) throw new Error("new Phaser.Game needs your config");
    config = given;
    settings.made = (settings.made ?? 0) + 1;
    T.config_ = given;
    this.config = given;
  };
  world.Phaser = {
    VERSION: "3.90.0", AUTO: 0, CANVAS: 1, WEBGL: 2, Game, Scene: class {}, Scale: { FIT: 3, CENTER_BOTH: 1 },
    Input: { Keyboard: { JustDown: (key) => { const just = key.just; key.just = false; return just; }, KeyCodes: new Proxy({}, { get: (_, name) => String(name) }) } },
    Math: { Between: (a, b) => a + Math.floor(Math.random() * (b - a + 1)), FloatBetween: (a, b) => a + Math.random() * (b - a),
      Clamp: (n, a, b) => Math.min(b, Math.max(a, n)), Distance: { Between: (a, b, c, d) => Math.hypot(a - c, b - d) } },
    Utils: { Array: { GetRandom: (list) => list[Math.floor(Math.random() * list.length)] } },
  };
  const emitter = {};
  const tell = (name, ...rest) => (listeners[name] ?? []).slice().forEach((item) => {
    if (item[2]) listeners[name].splice(listeners[name].indexOf(item), 1);
    item[0].call(item[1] ?? emitter, ...rest);
  });
  Object.assign(T, {
    things, loaded, sounds, animations, tweens: [], restarts: 0, paused: false,
    frames(n = 1) { for (let i = 0; i < n; i++) step(); return true; },
    press(name) { Object.assign(keyOf(name), { isDown: true, isUp: false, just: true }); tell(`keydown-${name.toUpperCase()}`); tell("keydown", { key: name }); return true; },
    release(...names) { for (const name of names.length ? names : Object.keys(keys)) Object.assign(keyOf(name), { isDown: false, isUp: true, just: false }); return true; },
    click(x, y) { tell("pointerdown", { x, y }); return true; },
    seen: (key) => things.filter((one) => one.texture.key === key && one.visible && !one.gone),
    // In the middle of the canvas, with the middle of the text, or about there with its corner.
    middle: (wanted) => things.some((one) => one.kind === "text" && wanted.test(one.text) && one.visible && !one.gone
      && (one.originX === 0.5 && one.originY === 0.5 ? Math.abs(one.x - 400) <= 20 && Math.abs(one.y - 300) <= 60
        : one.x >= 200 && one.x < 400 && one.y >= 200 && one.y <= 320)),
    words: () => things.filter((one) => one.kind === "text" && one.visible && !one.gone).map((one) => one.text).join(" | "),
  });
  return {
    start() {
      if (!config) throw new Error("the game was never made. Write  new Phaser.Game(config)");
      begin();
    },
  };
}

// ------------------------------------------------------------------ checks

vm.createContext(world);
const engine = library === "p5" ? p5() : phaser();
const explain = (error) => {
  const text = String(error?.message ?? error);
  if (library === "p5" && T.names[/^(\w+) is not defined$/.exec(text)?.[1]] !== undefined)
    return `${text}. p5.js knows it only in setup, in draw and in what they call`;
  if (/reading '(add|sound|physics|scene|time|input|anims)'/.test(text))
    return `${text}. Is this the scene there? Use an arrow function, or give the scene as the last value`;
  return text;
};
const place = (error) => /game\.vm:(\d+)/.exec(error?.stack ?? "")?.[1];
try {
  new vm.Script(fs.readFileSync(file, "utf8"), { filename: "game.vm" }).runInContext(world);
  if (library === "p5" || checks.some((check) => !check.bare)) engine.start();
} catch (error) {
  finish(`Your code stopped with an error${place(error) ? ` at line ${place(error)}` : ""}:\n\n${error?.name ?? "Error"}: ${explain(error)}`);
}
for (const check of checks) {
  let good = false, why = "";
  try {
    good = vm.runInContext(check.code, world);
  } catch (error) {
    why = `\n(${place(error) ? `line ${place(error)}: ` : ""}${explain(error)})`;
  }
  if (!good) finish(check.message + why);
}
finish("");
