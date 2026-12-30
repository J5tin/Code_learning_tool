const http = require("http");

let bio = "I like cats.";

const server = http.createServer((request, response) => {
  if (request.method === "GET") {
    response.end(bio);
  } else if (request.method === "PUT" || request.method === "PATCH") {
    let body = "";
    request.on("data", (chunk) => {
      body += chunk;
    });
    request.on("end", () => {
      if (request.method === "PUT") {
        bio += body;
      } else {
        bio += " " + body;
      }
      response.end(bio);
    });
  } else {
    response.writeHead(404);
    response.end();
  }
});

server.listen(3000, () => {
  console.log("Server running at http://localhost:3000");
});
