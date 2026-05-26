import os
from http.server import HTTPServer, BaseHTTPRequestHandler


class EnglishLearnHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.handle_request("GET")


    def do_POST(self):
        self.handle_request("POST")

    def do_PUT(self):
        self.handle_request("PUT")

    def do_PATCH(self):
        self.handle_request("PATCH")



def run():
    """
    启动 HTTP 服务器。

    :return:
    """

    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8009"))
    server = HTTPServer((host,port), EnglishLearnHandler)
    print(f"English Learn Server running on：http://{host}:{port}")
    server.serve_forever()

if __name__ == '__main__':
    run()