const http = require("http");

let mood = "";

const server = http.createServer((request, response) => {
  let body = "";
  request.on("data", (chunk) => {
    body += chunk;
  });

  request.on("end", () => {
    if (request.method === "GET") {
      response.end(mood ? `Current mood: ${mood}` : "No mood yet.");
    } else if (request.method === "POST") {
      mood = body;
      response.writeHead(201);
      response.end("Mood posted!");
    } else if (request.method === "PATCH") {
      if (mood) {
        mood = body;
        response.end("Mood updated!");
      } else {
        response.writeHead(404);
        response.end("No mood yet.");
      }
    } else if (request.method === "DELETE") {
      mood = "";
      response.end("Mood deleted!");
    } else {
      response.writeHead(405);
      response.end();
    }
  });
});

server.listen(3000, () => {
  console.log("Mood tracker at http://localhost:3000");
});
