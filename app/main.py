from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import signal
import sys


def get_response(path):
    if path == "/health":
        return 200, {"status": "healthy"}

    if path == "/":
        return 200, {
            "message": "Welcome to DevOps CI/CD Pipeline",
            "version": "1.0"
        }

    return 404, {"error": "Not found"}


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        status, data = get_response(self.path)
        body = json.dumps(data).encode()

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    server = HTTPServer(("0.0.0.0", 8080), Handler)
    print("Application running on port 8080", flush=True)
    server.serve_forever()
