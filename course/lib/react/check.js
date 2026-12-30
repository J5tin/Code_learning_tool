// Bundles the learner's App.js, runs it in jsdom and tries the checks of the task.
// node check.js FOLDER REQUEST VIEW   prints {"message": ..., "logged": [...]}
const util = require("node:util");
const fs = require("fs");
const path = require("path");
const { build } = require("esbuild");
const { JSDOM, VirtualConsole } = require("jsdom");

const [folder, request, view] = process.argv.slice(2);
const { checks, answers, router } = JSON.parse(fs.readFileSync(request, "utf8"));

const entry = `
import * as React from "react";
import { createRoot } from "react-dom/client";
import App from "./App.js";
${router ? 'import { MemoryRouter } from "react-router-dom";' : "const MemoryRouter = React.Fragment;"}
const start = () => {
  const root = createRoot(document.getElementById("root"));
  root.render(<MemoryRouter><App /></MemoryRouter>);
  return root;
};
if (window.checking_) window.learn_ = { start, act: React.act };
else start();
`;

function finish(message, logged = []) {
  fs.writeSync(1, JSON.stringify({ message, logged }));
  process.exit(0);
}

async function main() {
  let code;
  try {
    if (!fs.readFileSync(path.join(folder, "App.js"), "utf8").replace(/\/\*[\s\S]*?\*\/|\/\/.*/g, "").trim())
      return finish("App.js is still empty. Write a component App, with  export default  in front of it.");
    const made = await build({
      stdin: { contents: entry, resolveDir: folder, sourcefile: "start.js", loader: "jsx" },
      bundle: true, write: false, format: "iife", logLevel: "silent", jsx: "automatic", outdir: folder,
      loader: { ".js": "jsx" }, nodePaths: [path.join(__dirname, "node_modules")],
      define: { "process.env.NODE_ENV": '"development"' },
    });
    code = made.outputFiles.find((file) => file.path.endsWith(".js")).text;
    const css = made.outputFiles.find((file) => file.path.endsWith(".css"))?.text ?? "";
    fs.writeFileSync(view, "<!DOCTYPE html>\n<meta charset=\"utf-8\">\n<title>Preview</title>\n<style>" + css +
      "</style>\n<div id=\"root\"></div>\n<script>" + code.replaceAll("</script", "<\\/script") + "</script>\n");
  } catch (error) {
    const lines = (error.errors ?? [{ text: String(error) }]).map((e) =>
      e.location ? `${e.location.file.split("/").pop()}, line ${e.location.line}: ${e.text}\n    ${e.location.lineText.trim()}` : e.text);
    return finish("Your code does not build yet:\n\n" + lines.slice(0, 5).join("\n"));
  }

  const logged = [], warned = [], alerts = [], fetched = [], crashes = [];
  const quiet = new VirtualConsole();
  const put = (list) => (...parts) => list.push(util.format(...parts.map((p) => (typeof p === "object" ? JSON.stringify(p) : p))));
  quiet.on("log", put(logged));
  quiet.on("info", put(logged));
  quiet.on("error", (...parts) => put(/act\(/.test(String(parts[0])) ? [] : warned)(...parts));
  quiet.on("jsdomError", (error) => crashes.push(String(error.cause ?? error.detail ?? error.message ?? error)));
  const { window } = new JSDOM('<!DOCTYPE html><html><body><div id="root"></div></body></html>',
    { runScripts: "outside-only", url: "http://localhost/", virtualConsole: quiet, pretendToBeVisual: false });

  // A clock of our own, so that waiting takes no time.
  let now = 0, last = 0;
  const timers = new Map();
  const add = (again) => (f, ms = 0, ...rest) => {
    timers.set(++last, { f, at: now + Math.max(1, Number(ms) || 0), every: again ? Math.max(1, Number(ms) || 0) : 0, rest });
    return last;
  };
  const real = window.setTimeout.bind(window);
  const settle = async () => { for (let i = 0; i < 6; i++) await new Promise((done) => setImmediate(done)); };
  Object.assign(window, { MessageChannel, TextEncoder, TextDecoder, AbortController, Request, Response, Headers });
  Object.assign(window, {
    checking_: true, IS_REACT_ACT_ENVIRONMENT: true, setTimeout: add(false), setInterval: add(true),
    clearTimeout: (id) => timers.delete(id), clearInterval: (id) => timers.delete(id),
    alert: (text) => alerts.push(String(text)), offline: false,
    fetch: async (address) => {
      const url = String(address);
      fetched.push(url);
      if (window.offline) throw new window.TypeError("Failed to fetch");
      const found = Object.keys(answers).filter((key) => url.startsWith(key)).sort((a, b) => b.length - a.length)[0];
      const status = window.broken ? 500 : found ? 200 : 404;
      return { ok: status === 200, status, json: async () => JSON.parse(JSON.stringify(status === 200 ? answers[found] : {})),
        text: async () => JSON.stringify(status === 200 ? answers[found] : {}) };
    },
  });

  let act;
  const doing = async (f) => { await act(async () => { await f(); await settle(); }); };
  const the = (what) => {
    const element = typeof what === "string" ? window.document.querySelector(what) : what;
    if (!element) throw new Error(`there is no ${typeof what === "string" ? what : "such element"} on the page`);
    return element;
  };
  const fire = (what, Kind, name, init) => doing(() => the(what).dispatchEvent(new window[Kind](name, { bubbles: true, cancelable: true, ...init })));
  const helpers = {
    $: (selector) => window.document.querySelector(selector),
    $$: (selector) => [...window.document.querySelectorAll(selector)],
    text: (what = "#root") => {
      const element = typeof what === "string" ? window.document.querySelector(what) : what;
      return element ? element.textContent.replace(/\s+/g, " ").trim() : "";
    },
    button: (label) => [...window.document.querySelectorAll("button, input[type=submit], a")].find((b) => (b.textContent || b.value).includes(label)),
    click: (what) => doing(() => the(what).click()),
    key: (what, key, name = "keydown") => fire(what, "KeyboardEvent", name, { key }),
    over: (what) => fire(what, "MouseEvent", "mouseover", {}),
    out: (what) => fire(what, "MouseEvent", "mouseout", {}),
    focus: (what) => doing(() => { the(what).focus(); }),
    blur: (what) => doing(() => { the(what).blur(); }),
    submit: (what) => fire(what, "Event", "submit", {}),
    type: (what, value) => doing(() => {
      const field = the(what);
      const kind = { TEXTAREA: "HTMLTextAreaElement", SELECT: "HTMLSelectElement" }[field.tagName] ?? "HTMLInputElement";
      Object.getOwnPropertyDescriptor(window[kind].prototype, "value").set.call(field, value);
      field.dispatchEvent(new window.Event(field.tagName === "SELECT" ? "change" : "input", { bubbles: true }));
    }),
    wait: async (ms) => {
      const end = now + ms;
      for (;;) {
        const [id, next] = [...timers].filter(([, t]) => t.at <= end).sort((a, b) => a[1].at - b[1].at)[0] ?? [];
        if (!next) break;
        now = next.at;
        if (next.every) next.at += next.every;
        else timers.delete(id);
        await doing(() => next.f(...next.rest));
      }
      now = end;
    },
    logged, warned, alerts, fetched, document: window.document, window,
  };
  // Starts the app afresh, after changing window with f.
  helpers.restart = async (f = () => {}) => {
    await act(async () => helpers.root.unmount());
    timers.clear();
    f(window);
    await doing(() => { helpers.root = window.learn_.start(); });
  };
  try {
    window.eval(code);
    if (!window.learn_) throw new Error(crashes[0] ?? "The code ended before the app started.");
    act = window.learn_.act;
    await doing(() => { helpers.root = window.learn_.start(); });
  } catch (error) {
    return finish("Your app stopped with an error:\n\n" + (error?.message ?? error).toString().split("\n    at")[0], logged);
  }
  const names = Object.keys(helpers).filter((name) => name !== "root" && name !== "restart");
  for (const check of checks) {
    let good = false, why = "";
    try {
      const run = new (async () => {}).constructor(...names, "restart", `return (${check.code});`);
      good = await run(...names.map((name) => helpers[name]), helpers.restart);
    } catch (error) {
      why = String(error?.message ?? error);
    }
    if (crashes.length) return finish("Your app stopped with an error:\n\n" + crashes[0], logged);
    if (!good) {
      const page = window.document.querySelector("#root").innerHTML;
      return finish(check.message + (why ? `\n(${why})` : "") + (warned[0] ? `\n\nReact says: ${warned[0].slice(0, 300)}` : "")
        + "\n\nYour page is now:\n" + page.slice(0, 700), logged);
    }
  }
  finish("", logged);
}
process.on("unhandledRejection", (error) => finish("Your app stopped with an error:\n\n" + (error?.message ?? error)));
main();
