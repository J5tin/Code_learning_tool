const http = require("http");

let status = "brb, lunch";

const server = http.createServer((request, response) => {
  if (request.method === "DELETE") {
    if (status) {
      status = "";
      response.end("Status deleted!");
    } else {
      response.end("No status to delete.");
    }
  } else if (request.method === "GET") {
    response.end(status);
  } else {
    response.writeHead(404);
    response.end();
  }
});

server.listen(3000, () => {
  console.log("Server running at http://localhost:3000");
});
