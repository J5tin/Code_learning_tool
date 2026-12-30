const http = require("http");

const server = http.createServer((request, response) => {
  if (request.method === "POST") {
    let tweet = "";
    request.on("data", (chunk) => {
      tweet += chunk;
    });
    request.on("end", () => {
      console.log("New tweet:", tweet);
      response.end("Tweet received!");
    });
  } else {
    response.writeHead(404);
    response.end("Go back to your terminal!");
  }
});

server.listen(3000, () => {
  console.log("Server running at http://localhost:3000");
});
