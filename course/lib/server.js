// Loaded before a learner's server (node -r). Takes a free port instead of theirs, sends the
// requests in REQUESTS_, and writes what came back to the file ANSWERS_.
"use strict";
const fs = require("fs");
const http = require("http");
const util = require("util");

const requests = JSON.parse(process.env.REQUESTS_);
const logged = [];
const log = console.log;
console.log = console.error = (...parts) => { logged.push(util.format(...parts)); log(...parts); };
const answers = {port: null, replies: []};
const save = () => fs.writeFileSync(process.env.ANSWERS_, JSON.stringify(answers));
save();

function send({method = "GET", path = "/", body = ""}, port) {
  return new Promise((done) => {
    const before = logged.length;
    const finish = (reply) => done({...reply, logged: logged.slice(before).join("\n")});
    const request = http.request({port, method, path, agent: false}, (response) => {
      let text = "";
      response.setEncoding("utf8");
      response.on("data", (chunk) => { text += chunk; });
      response.on("end", () => finish({status: response.statusCode, type: response.headers["content-type"] || "", text}));
    });
    request.setTimeout(700, () => { request.destroy(); finish({status: 0, type: "", text: ""}); });
    request.on("error", () => finish({status: 0, type: "", text: ""}));
    request.end(body);
  });
}

const listen = http.Server.prototype.listen;
http.Server.prototype.listen = function (port, ...rest) {
  answers.port = typeof port === "object" ? port.port : Number(port);
  const ready = rest.find((part) => typeof part === "function");
  return listen.call(this, 0, "localhost", async () => {
    if (ready) ready.call(this);
    for (const request of requests) answers.replies.push(await send(request, this.address().port));
    save();
    process.exit(0);
  });
};
