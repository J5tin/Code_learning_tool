// A small stand-in for a web browser. It loads a page with its styles and scripts, then tries
// the checks: node page.js FOLDER CHECKS.json prints the message of the first one that fails.
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const util = require("util");

const VOID = new Set("area base br col embed hr img input link meta source track wbr".split(" "));
const CLOSES = {li: ["li"], option: ["option"], tr: ["tr", "td", "th"], td: ["td", "th"], th: ["td", "th"],
  dt: ["dt", "dd"], dd: ["dt", "dd"]};
const OPTIONAL = new Set(["li", "p", "td", "th", "tr", "option", "dt", "dd", "tbody", "thead", "html", "body", "head"]);
const ENDS_P = new Set(("address article aside blockquote div dl fieldset figure footer form h1 h2 h3 h4 h5 h6 "
  + "header hr main nav ol p pre section table ul").split(" "));
const ENTITIES = {amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: "\u00a0", copy: "©", hearts: "♥"};
const problems = [];

const decode = (text) => text.replace(/&(#x?[\da-f]+|\w+);/gi, (all, name) => {
  if (name[0] !== "#") return ENTITIES[name] ?? all;
  return String.fromCodePoint(/^#x/i.test(name) ? parseInt(name.slice(2), 16) : Number(name.slice(1)));
});
const camel = (name) => name.replace(/-(\w)/g, (_, letter) => letter.toUpperCase());
const dashed = (name) => name.replace(/[A-Z]/g, (letter) => "-" + letter.toLowerCase());

class Text {
  constructor(text) { this.text = String(text); this.parentNode = null; }
  get textContent() { return this.text; }
  get outerHTML() { return this.text; }
}

class Element {
  constructor(tag) {
    this.tag = tag.toLowerCase();
    this.attributes = {};
    this.childNodes = [];
    this.parentNode = null;
    this.listeners = {};
    const element = this;
    this.style = new Proxy({}, {
      get: (_, name) => typeof name !== "string" ? undefined : name === "setProperty"
        ? (key, value) => { element.inline()[key] = value; element.saveStyle(); }
        : element.inline()[dashed(name)] ?? "",
      set: (_, name, value) => {
        element.inline()[dashed(name)] = String(value);
        element.saveStyle();
        return true;
      },
    });
    this.dataset = new Proxy({}, {
      get: (_, name) => element.attributes["data-" + dashed(String(name))],
      set: (_, name, value) => { element.attributes["data-" + dashed(name)] = String(value); return true; },
    });
    this.classList = {
      list: () => (element.attributes.class || "").split(/\s+/).filter(Boolean),
      contains: (name) => element.classList.list().includes(name),
      add: (...names) => { element.className = [...new Set([...element.classList.list(), ...names])].join(" "); },
      remove: (...names) => {
        element.className = element.classList.list().filter((name) => !names.includes(name)).join(" ");
      },
      toggle: (name, force) => {
        const on = force ?? !element.classList.contains(name);
        element.classList[on ? "add" : "remove"](name);
        return on;
      },
      replace: (from, to) => { element.classList.remove(from); element.classList.add(to); },
    };
  }
  inline() {
    if (this.styleText !== (this.attributes.style || "")) {
      this.styleText = this.attributes.style || "";
      this.styles = Object.fromEntries(declarations(this.styleText));
    }
    return this.styles || (this.styles = {});
  }
  saveStyle() {
    this.styleText = Object.entries(this.styles).filter(([, value]) => value !== "")
      .map(([name, value]) => `${name}: ${value}`).join("; ");
    this.attributes.style = this.styleText;
  }
  get tagName() { return this.tag.toUpperCase(); }
  get children() { return this.childNodes.filter((node) => node instanceof Element); }
  get parentElement() { return this.parentNode; }
  get firstElementChild() { return this.children[0] ?? null; }
  get lastElementChild() { return this.children.at(-1) ?? null; }
  get nextElementSibling() { return this.sibling(1); }
  get previousElementSibling() { return this.sibling(-1); }
  sibling(step) {
    const all = this.parentNode ? this.parentNode.children : [this];
    return all[all.indexOf(this) + step] ?? null;
  }
  get textContent() { return this.childNodes.map((node) => node.textContent).join(""); }
  set textContent(text) { this.replaceChildren(new Text(text ?? "")); }
  get innerText() { return this.textContent; }
  set innerText(text) { this.textContent = text; }
  get innerHTML() { return this.childNodes.map((node) => node.outerHTML).join(""); }
  set innerHTML(html) { this.replaceChildren(...parse(String(html), false).childNodes); }
  get outerHTML() {
    const given = Object.entries(this.attributes).map(([name, value]) => ` ${name}="${value}"`).join("");
    return `<${this.tag}${given}>` + (VOID.has(this.tag) ? "" : `${this.innerHTML}</${this.tag}>`);
  }
  get value() {
    if (this.typed !== undefined) return this.typed;
    if (this.tag === "textarea") return this.textContent;
    if (this.tag === "select") {
      const options = this.querySelectorAll("option");
      const chosen = options.find((option) => "selected" in option.attributes) ?? options[0];
      return chosen ? chosen.value : "";
    }
    return this.attributes.value ?? (this.tag === "option" ? this.textContent.trim() : "");
  }
  set value(text) { this.typed = String(text); }
  get checked() { return this.ticked ?? "checked" in this.attributes; }
  set checked(on) { this.ticked = Boolean(on); }
  getAttribute(name) { return this.attributes[name.toLowerCase()] ?? null; }
  setAttribute(name, value) { this.attributes[name.toLowerCase()] = String(value); }
  removeAttribute(name) { delete this.attributes[name.toLowerCase()]; }
  hasAttribute(name) { return name.toLowerCase() in this.attributes; }
  replaceChildren(...nodes) {
    for (const node of this.childNodes) node.parentNode = null;
    this.childNodes = [];
    this.append(...nodes);
  }
  insert(nodes, at) {
    for (let node of [...nodes]) {
      if (!(node instanceof Element || node instanceof Text)) node = new Text(node);
      if (node.parentNode) node.parentNode.removeChild(node);
      node.parentNode = this;
      this.childNodes.splice(at++, 0, node);
    }
  }
  append(...nodes) { this.insert(nodes, this.childNodes.length); }
  prepend(...nodes) { this.insert(nodes, 0); }
  appendChild(node) { this.append(node); return node; }
  insertBefore(node, before) {
    this.insert([node], before ? this.childNodes.indexOf(before) : this.childNodes.length);
    return node;
  }
  insertAdjacentHTML(place, html) {
    const nodes = parse(html, false).childNodes;
    if (place === "beforeend") this.append(...nodes);
    else if (place === "afterbegin") this.prepend(...nodes);
    else this.parentNode.insert(nodes, this.parentNode.childNodes.indexOf(this) + (place === "afterend" ? 1 : 0));
  }
  removeChild(node) {
    this.childNodes = this.childNodes.filter((other) => other !== node);
    node.parentNode = null;
    return node;
  }
  remove() { if (this.parentNode) this.parentNode.removeChild(this); }
  addEventListener(type, act) { (this.listeners[type] ??= []).push(act); }
  removeEventListener(type, act) {
    this.listeners[type] = (this.listeners[type] || []).filter((other) => other !== act);
  }
  dispatchEvent(event) {
    event.target ??= this;
    for (let at = this; at; at = event.bubbles === false ? null : at.parentNode) {
      event.currentTarget = at;
      for (const act of [...(at.listeners[event.type] || [])]) act.call(at, event);
      if (typeof at["on" + event.type] === "function") at["on" + event.type](event);
      else if (at.attributes["on" + event.type]) {
        context.event = event;
        context.this_ = at;
        vm.runInContext(`(function (event) { ${at.attributes["on" + event.type]} }).call(this_, event)`, context);
      }
      if (event.stopped) break;
    }
    return !event.defaultPrevented;
  }
  fire(type, more = {}) {
    return this.dispatchEvent({type, preventDefault() { this.defaultPrevented = true; },
      stopPropagation() { this.stopped = true; }, ...more});
  }
  click() {
    if (this.disabled) return;
    if (this.attributes.type === "checkbox") this.checked = !this.checked;
    if (this.attributes.type === "radio") this.checked = true;
    const form = this.closest("form");
    if (this.fire("click") && form && (this.attributes.type === "submit"
        || (this.tag === "button" && !this.attributes.type))) form.fire("submit");
  }
  focus() { this.fire("focus", {bubbles: false}); }
  blur() { this.fire("blur", {bubbles: false}); }
  scrollIntoView() {}
  reset() { this.all().forEach((element) => { delete element.typed; delete element.ticked; }); }
  all() { return this.children.flatMap((child) => [child, ...child.all()]); }
  matches(selector) { return selectors(selector).some((parts) => fits(this, parts)); }
  closest(selector) {
    for (let at = this; at; at = at.parentNode) if (at.matches(selector)) return at;
    return null;
  }
  querySelectorAll(selector) {
    const wanted = selectors(selector);
    return this.all().filter((element) => wanted.some((parts) => fits(element, parts)));
  }
  querySelector(selector) { return this.querySelectorAll(selector)[0] ?? null; }
  getElementsByClassName(name) { return this.querySelectorAll("." + name); }
  getElementsByTagName(name) { return this.querySelectorAll(name); }
}
for (const name of ["id", "src", "alt", "title", "type", "name", "placeholder", "rel", "target", "width", "height",
  "min", "max", "action", "method"]) {
  Object.defineProperty(Element.prototype, name, {
    get() { return this.attributes[name] ?? ""; },
    set(value) { this.attributes[name] = String(value); },
  });
}
for (const [name, attribute] of [["className", "class"], ["href", "href"], ["htmlFor", "for"]]) {
  Object.defineProperty(Element.prototype, name, {
    get() { return this.attributes[attribute] ?? ""; },
    set(value) { this.attributes[attribute] = String(value); },
  });
}
for (const name of ["disabled", "required", "hidden"]) {
  Object.defineProperty(Element.prototype, name, {
    get() { return name in this.attributes; },
    set(on) { if (on) this.attributes[name] = ""; else delete this.attributes[name]; },
  });
}

function parse(html, whole = true) {
  const root = new Element("root");
  let open = [root];
  const token = /<!--[\s\S]*?(?:-->|$)|<!doctype[^>]*>|<\/([a-z][\w-]*)\s*>|<([a-z][\w-]*)((?:\s+[^\s=>\/"'<]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>"']+))?|\s*\/(?!>))*)\s*(\/?)>/gi;
  const report = (message) => { if (whole) problems.push(message); };
  const addText = (text) => {
    if (!text) return;
    const bad = text.match(/<\/?[a-z][^\n]{0,40}/i);
    if (bad) report(`This tag is not complete: ${bad[0].trim()}`);
    open.at(-1).append(new Text(decode(text)));
  };
  let at = 0;
  let found;
  while ((found = token.exec(html))) {
    addText(html.slice(at, found.index));
    at = token.lastIndex;
    if (found[1]) {
      const tag = found[1].toLowerCase();
      let depth = open.length - 1;
      while (depth > 0 && open[depth].tag !== tag) depth--;
      if (!depth) { report(`</${tag}> closes a tag that is not open.`); continue; }
      for (const left of open.slice(depth + 1)) {
        if (!OPTIONAL.has(left.tag)) report(`<${left.tag}> is not closed before </${tag}>.`);
      }
      open = open.slice(0, depth);
    } else if (found[2]) {
      const element = new Element(found[2]);
      const tag = element.tag;
      for (const [, name, , twice, once, bare] of found[3].matchAll(
        /([^\s=>\/"'<]+)(\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>"']+)))?/g)) {
        element.attributes[name.toLowerCase()] ??= decode(twice ?? once ?? bare ?? "");
      }
      if (ENDS_P.has(tag) && open.at(-1).tag === "p") open.pop();
      while (CLOSES[tag]?.includes(open.at(-1).tag)) open.pop();
      open.at(-1).append(element);
      if (VOID.has(tag)) continue;
      if (["script", "style", "textarea", "title"].includes(tag)) {
        const end = new RegExp(`</${tag}\\s*>`, "i").exec(html.slice(at));
        if (!end) report(`<${tag}> is never closed.`);
        const text = html.slice(at, end ? at + end.index : undefined);
        if (text) element.append(new Text(text));
        at = token.lastIndex = end ? at + end.index + end[0].length : html.length;
      } else open.push(element);
    }
  }
  addText(html.slice(at));
  for (const left of open.slice(1)) if (!OPTIONAL.has(left.tag)) report(`<${left.tag}> is never closed.`);
  return root;
}

// ---------------------------------------------------------------- selectors and styles

const PIECE = /([\w-]+|\*)|#([\w-]+)|\.([\w-]+)|\[\s*([\w-]+)\s*(?:([~^$*|]?=)\s*(?:"([^"]*)"|'([^']*)'|([^\]\s]+))\s*)?\]|::?([\w-]+)(?:\(([^)]*)\))?/y;
const known = new Map();

function selectors(text) {
  if (!known.has(text)) known.set(text, text.split(/,(?![^(]*\))/).map(selector));
  return known.get(text);
}

function selector(text) {
  const parts = [];
  let joint = "";
  const source = text.trim();
  let at = 0;
  while (at < source.length) {
    const between = /\s*([>+~])\s*|\s+/y;
    between.lastIndex = at;
    const gap = between.exec(source);
    if (gap) { joint = gap[1] || " "; at = between.lastIndex; }
    const compound = [];
    for (;;) {
      PIECE.lastIndex = at;
      const piece = PIECE.exec(source);
      if (!piece || (piece[1] && compound.length)) break;
      compound.push(piece);
      at = PIECE.lastIndex;
    }
    if (!compound.length) return [{joint: "", compound: [], never: true}];
    parts.push({joint, compound});
  }
  return parts.length ? parts : [{joint: "", compound: [], never: true}];
}

const states = new Set(["hover", "focus", "active", "visited", "focus-visible", "focus-within", "checked", "disabled"]);

function fitsPiece(element, piece, state) {
  const [, tag, id, name, attribute, how, twice, once, bare, pseudo, argument] = piece;
  if (tag) return tag === "*" || tag.toLowerCase() === element.tag;
  if (id) return element.attributes.id === id;
  if (name) return element.classList.contains(name);
  if (attribute) {
    const have = element.attributes[attribute.toLowerCase()];
    const want = twice ?? once ?? bare;
    if (have === undefined) return false;
    return !how || (how === "=" && have === want) || (how === "^=" && have.startsWith(want))
      || (how === "$=" && have.endsWith(want)) || (how === "*=" && have.includes(want))
      || (how === "~=" && have.split(/\s+/).includes(want));
  }
  const place = element.parentNode ? element.parentNode.children.indexOf(element) + 1 : 1;
  const count = element.parentNode ? element.parentNode.children.length : 1;
  if (pseudo === "first-child") return place === 1;
  if (pseudo === "last-child") return place === count;
  if (pseudo === "root") return element.tag === "html";
  if (pseudo === "not") return !element.matches(argument);
  if (pseudo === "nth-child") {
    const text = argument.replace(/\s/g, "").replace("odd", "2n+1").replace("even", "2n");
    if (!text.includes("n")) return place === Number(text);
    const [step, start] = text.split("n");
    const by = step === "" || step === "+" ? 1 : step === "-" ? -1 : Number(step);
    const times = (place - Number(start || 0)) / by;
    return Number.isInteger(times) && times >= 0;
  }
  return pseudo === state || (pseudo === "disabled" && element.disabled) || (pseudo === "checked" && element.checked);
}

function fits(element, parts, state = "", index = parts.length - 1) {
  const {compound, never, joint} = parts[index];
  if (never || !compound.every((piece) => fitsPiece(element, piece, state))) return false;
  if (index === 0) return true;
  if (joint === ">") return Boolean(element.parentNode) && fits(element.parentNode, parts, state, index - 1);
  if (joint === "+") {
    return Boolean(element.previousElementSibling) && fits(element.previousElementSibling, parts, state, index - 1);
  }
  let at = element;
  while ((at = joint === "~" ? at.previousElementSibling : at.parentNode)) {
    if (fits(at, parts, state, index - 1)) return true;
  }
  return false;
}

function weight(parts) {
  const pieces = parts.flatMap((part) => part.compound);
  return pieces.filter((p) => p[2]).length * 10000 + pieces.filter((p) => p[3] || p[4] || p[9]).length * 100
    + pieces.filter((p) => p[1] && p[1] !== "*").length;
}

const BOXES = {margin: "margin-?", padding: "padding-?", "border-width": "border-?-width",
  "border-style": "border-?-style", "border-color": "border-?-color"};
const SIDES = ["top", "right", "bottom", "left"];
const LINES = new Set("none hidden solid dashed dotted double groove ridge inset outset".split(" "));
const words = (value) => value.match(/(?:[^\s(]+\([^)]*\)|[^\s])+/g) || [];

// One declaration can set several properties: margin sets four.
function expand(name, value) {
  const all = [[name, value]];
  if (BOXES[name]) {
    const [top, right = top, bottom = top, left = right] = words(value);
    [top, right, bottom, left].forEach((part, i) => all.push([BOXES[name].replace("?", SIDES[i]), part]));
  } else if (name === "border" || /^border-(top|right|bottom|left)$/.test(name)) {
    for (const part of words(value)) {
      const kind = LINES.has(part) ? "style" : /^[\d.]|^(thin|medium|thick)$/.test(part) ? "width" : "color";
      all.push(...(name === "border" ? expand(`border-${kind}`, part) : [[`${name}-${kind}`, part]]));
    }
  } else if (name === "background") {
    for (const part of words(value)) {
      if (/^url\(|gradient\(/.test(part)) all.push(["background-image", part]);
      else if (/repeat/.test(part)) all.push(["background-repeat", part]);
      else if (/^(center|top|bottom|left|right|cover|contain|fixed|scroll|\/|[\d.]+(px|%)?)$/.test(part)) continue;
      else all.push(["background-color", part]);
    }
  } else if (name === "font") {
    const size = value.match(/([\d.]+(?:px|em|rem|pt|%))(?:\/([\d.]+\w*))?\s+(.+)$/);
    if (size) {
      all.push(["font-size", size[1]], ["font-family", size[3]]);
      if (size[2]) all.push(["line-height", size[2]]);
      if (/\bitalic\b/.test(value)) all.push(["font-style", "italic"]);
      const heavy = value.match(/\b(bold|[1-9]00)\b/);
      if (heavy) all.push(["font-weight", heavy[1]]);
    }
  } else if (name === "flex-flow") {
    for (const part of words(value)) all.push([/wrap/.test(part) ? "flex-wrap" : "flex-direction", part]);
  } else if (name === "flex") {
    const parts = words(value);
    const numbers = parts.filter((part) => /^[\d.]+$/.test(part));
    all.push(["flex-grow", numbers[0] ?? "1"], ["flex-shrink", numbers[1] ?? "1"],
      ["flex-basis", parts.find((part) => !/^[\d.]+$/.test(part)) ?? "0"]);
  } else if (name === "text-decoration") {
    all.push(["text-decoration-line", words(value)[0] ?? ""]);
  } else if (name === "gap") {
    const [row, column = row] = words(value);
    all.push(["row-gap", row], ["column-gap", column]);
  }
  return all;
}

function declarations(text, report = () => {}) {
  const all = [];
  for (const piece of text.split(/;(?![^(]*\))/)) {
    if (!piece.trim()) continue;
    const [, name, value] = piece.match(/^\s*([\w-]+)\s*:\s*([\s\S]+?)\s*$/) || [];
    if (!name) { report(`This line of CSS is not  property: value;  →  ${piece.trim().split("\n")[0]}`); continue; }
    if (/\n\s*[\w-]+\s*:/.test(value)) {
      report(`A semicolon is missing after  ${name}: ${value.split("\n")[0].trim()}`);
      continue;
    }
    if (/color$/i.test(name) && /^[a-z]+ [a-z]+$/i.test(value)) {
      report(`${value} is not a color. The names of colors have no spaces.`);
    }
    all.push([name.toLowerCase(), value.replace(/\s+/g, " ")]);
  }
  return all;
}

const rules = [];
function readStyles(text) {
  const css = text.replace(/\/\*[\s\S]*?\*\//g, " ");
  if (css.split("{").length !== css.split("}").length) problems.push("In the CSS, { and } do not match up.");
  let at = 0;
  let found;
  const head = /\s*([^{};]+)([{;])/y;
  head.lastIndex = 0;
  while ((found = head.exec(css))) {
    const title = found[1].trim();
    at = head.lastIndex;
    if (found[2] === ";") continue;
    if (/^@/.test(title)) {
      let depth = 1;
      while (at < css.length && depth) { if (css[at] === "{") depth++; if (css[at] === "}") depth--; at++; }
      rules.push({at: title, text: css.slice(head.lastIndex, at - 1)});
    } else {
      const end = css.indexOf("}", at);
      const inside = css.slice(at, end < 0 ? undefined : end);
      at = end < 0 ? css.length : end + 1;
      const own = declarations(inside, (message) => problems.push(message));
      for (const parts of selectors(title)) {
        if (parts[0].never) problems.push(`This selector is not right: ${title}`);
        rules.push({parts, title, weight: weight(parts), own});
      }
    }
    head.lastIndex = at;
  }
}

const INHERITED = new Set(("color cursor font-family font-size font-style font-weight letter-spacing line-height "
  + "list-style-type text-align text-transform visibility word-spacing").split(" "));
const DEFAULTS = {position: "static", "flex-direction": "row", "background-color": "transparent"};

function styled(element, name, state = "") {
  let best = "";
  let strength = -1;
  const offer = (declared, power) => {
    for (const [key, value] of declared) {
      for (const [part, given] of expand(key, value)) {
        const own = power + (/!important/.test(given) ? 1e9 : 0);
        if (part === name && own >= strength) { best = given.replace(/\s*!important/, ""); strength = own; }
      }
    }
  };
  for (const rule of rules) {
    const pseudo = rule.parts?.at(-1).compound.some((p) => p[9] && !states.has(p[9]) && /before|after|first-l/.test(p[9]));
    if (rule.parts && !pseudo && fits(element, rule.parts, state)) offer(rule.own, rule.weight);
  }
  offer(Object.entries(element.inline()), 1e8);
  if (best === "inherit" || (!best && INHERITED.has(name))) {
    return element.parentNode ? styled(element.parentNode, name, state) : "";
  }
  return best.toLowerCase().replace(/\s*,\s*/g, ", ") || DEFAULTS[name] || "";
}

// ---------------------------------------------------------------- the window

const [folder, checksFile] = process.argv.slice(2);
const {page: file = "index.html", checks, answers = {}} = JSON.parse(fs.readFileSync(checksFile, "utf8"));
const read = (name) => fs.readFileSync(path.join(folder, name), "utf8");
const root = parse(read(file));
const logged = [];
const asked = [];
const timers = [];
let clock = 0;
let nextTimer = 1;

const document = root;
Object.defineProperties(document, {
  documentElement: {get: () => root.querySelector("html") ?? root},
  body: {get: () => root.querySelector("body") ?? root},
  head: {get: () => root.querySelector("head") ?? root},
});
document.title = root.querySelector("title")?.textContent ?? "";
document.getElementById = (id) => root.all().find((element) => element.attributes.id === id) ?? null;
document.createElement = (tag) => new Element(tag);
document.createTextNode = (text) => new Text(text);

const later = (act, delay = 0, every = false, ...rest) => {
  timers.push({id: nextTimer, at: clock + Number(delay), every: every ? Math.max(1, Number(delay)) : 0, act, rest});
  return nextTimer++;
};
const stop = (id) => { const i = timers.findIndex((timer) => timer.id === id); if (i >= 0) timers.splice(i, 1); };
const settle = async () => { for (let i = 0; i < 12; i++) await new Promise((next) => setImmediate(next)); };
const wait = async (time) => {
  const end = clock + time;
  await settle();
  for (;;) {
    const due = timers.filter((timer) => timer.at <= end).sort((a, b) => a.at - b.at || a.id - b.id)[0];
    if (!due) break;
    clock = Math.max(clock, due.at);
    if (due.every) due.at += due.every; else stop(due.id);
    due.act(...due.rest);
    await settle();
  }
  clock = end;
};
const log = (...parts) => { logged.push(util.format(...parts)); };
const context = {
  document, console: {log, error: log, warn: log, info: log, table: log}, alert: (text) => { asked.push(String(text)); },
  prompt: (text) => { asked.push(String(text)); return "7"; }, confirm: (text) => { asked.push(String(text)); return true; },
  setTimeout: (act, delay, ...rest) => later(act, delay, false, ...rest),
  setInterval: (act, delay, ...rest) => later(act, delay, true, ...rest), clearTimeout: stop, clearInterval: stop,
  addEventListener: (type, act) => { if (/load/i.test(type)) later(act, 0, false, {type}); else root.addEventListener(type, act); },
  fetch: async (url) => {
    asked.push(String(url));
    const answer = context.offline || context.broken ? undefined : answers[Object.keys(answers).find((part) => String(url).includes(part))];
    if (context.offline) throw new TypeError("Failed to fetch");
    const body = answer === undefined ? {} : answer;
    return {ok: answer !== undefined, status: answer === undefined ? 404 : 200, json: async () => body,
      text: async () => JSON.stringify(body)};
  },
  localStorage: {data: {}, getItem(key) { return this.data[key] ?? null; }, setItem(key, value) { this.data[key] = String(value); },
    removeItem(key) { delete this.data[key]; }, clear() { this.data = {}; }},
  getComputedStyle: (element) => new Proxy({}, {get: (_, name) => styled(element, dashed(String(name)))}),
  structuredClone, URL, URLSearchParams,
};
document.addEventListener = (type, act) => {
  if (type === "DOMContentLoaded") later(act, 0, false, {type}); else Element.prototype.addEventListener.call(root, type, act);
};
context.window = context.globalThis = context;
vm.createContext(context);

const local = (link) => link && !/^(https?:)?\/\//.test(link);
const finish = (message) => { process.stdout.write(JSON.stringify({message, logged})); process.exit(0); };

(async () => {
  for (const element of root.all()) {
    if (element.tag === "style") readStyles(element.textContent);
    if (element.tag === "link" && element.attributes.rel === "stylesheet" && local(element.attributes.href)) {
      if (!fs.existsSync(path.join(folder, element.attributes.href))) problems.push(`There is no file ${element.attributes.href}.`);
      else readStyles(read(element.attributes.href));
    }
  }
  const scripts = root.querySelectorAll("script");
  scripts.sort((a, b) => ("defer" in a.attributes) - ("defer" in b.attributes));
  for (const script of scripts) {
    const from = script.attributes.src;
    if (from && !local(from)) continue;
    if (from && !fs.existsSync(path.join(folder, from))) { problems.push(`There is no file ${from}.`); continue; }
    try {
      vm.runInContext(from ? read(from) : script.textContent, context, {filename: from || file});
    } catch (error) {
      const place = String(error.stack).match(/([\w.-]+\.(?:js|html)):(\d+)/);
      finish(`The script stopped with an error${place ? ` in ${place[1]}, line ${place[2]}` : ""}:\n\n${error.name}: ${error.message}`);
    }
  }
  await wait(0);
  context.reload = () => {
    for (const script of scripts) {
      if (script.attributes.src && !local(script.attributes.src)) continue;
      const code = script.attributes.src ? read(script.attributes.src) : script.textContent;
      vm.runInContext(`{\n${code}\n}`, context);
    }
  };
  if (problems.length) finish(problems[0]);
  const css = (wanted, name, state) => {
    const element = typeof wanted === "string" ? root.querySelector(wanted) : wanted;
    return element ? styled(element, name, state) : "";
  };
  Object.assign(context, {
    $: (wanted) => root.querySelector(wanted), $$: (wanted) => root.querySelectorAll(wanted), wait, logged, asked, rules,
    text: (wanted) => (typeof wanted === "string" ? root.querySelector(wanted) : wanted)?.textContent.replace(/\s+/g, " ").trim() ?? "",
    css,
    // The same value on all four sides: sides("nav", "padding", "7px"), or ("nav", "border", "3px", "solid", "purple")
    sides: (wanted, name, ...values) => SIDES.every((side) => (name === "border" ? ["width", "style", "color"] : [""])
      .every((kind, i) => {
        if (values[i] === undefined) return true;
        const given = css(wanted, `${name}-${side}${kind && "-" + kind}`).replace("gray", "grey");
        return given === values[i] || (values[i] === "0px" && given === "0");
      })),
    submits: (form) => root.querySelectorAll(`${form} input[type=submit], ${form} button`)
      .some((one) => one.tag === "input" || !["button", "reset"].includes((one.getAttribute("type") ?? "").toLowerCase())),
    // The text of the label of a field, which has a for or goes around it.
    labelled: (field) => field && root.querySelectorAll("label").find((label) => label.textContent.trim()
      && (field.getAttribute("id") && label.getAttribute("for") === field.getAttribute("id") || label.querySelectorAll(field.tag).includes(field)))?.textContent.replace(/\s+/g, " ").trim(),
  });
  for (const check of checks) {
    let passed = false;
    let problem = "";
    try {
      passed = await vm.runInContext(`(async () => (${check.code}))()`, context);
    } catch (error) {
      problem = `\n\n(${error.name}: ${error.message})`;
    }
    if (!passed) finish(check.message + problem);
  }
  finish("");
})().catch((error) => finish(`The script stopped with an error:\n\n${error.name}: ${error.message}`));
process.on("unhandledRejection", () => {});
