from http.server import BaseHTTPRequestHandler, HTTPServer
import json, os

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            payload = {"status": "ok", "service": "week15-demo"}
        else:
            payload = {"message": "Cloud logic running",
                       "environment": os.getenv("APP_ENV", "local")}
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode())

HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()