const http = require("http");

const server = http.createServer((request, response) => {
  let status = 200;
  let content = "";

  if (request.url === "/") {
    content = "<h1>Welcome</h1>";
  } else if (request.url === "/kitchen") {
    content = "<h1>Kitchen</h1>";
  } else if (request.url === "/bedroom") {
    content = "<h1>Bedroom</h1>";
  } else {
    status = 404;
    content = "<h1>Not Found</h1>";
  }

  response.writeHead(status, { "Content-Type": "text/html" });
  response.end(content);
});

server.listen(3000, () => {
  console.log("Dream house at http://localhost:3000");
});
