from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        with open('contacts.html', 'r', encoding='utf-8') as f:
            self.wfile.write(f.read().encode('utf-8'))

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)

        print("Получено:", post_data.decode('utf-8'))

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")


server = HTTPServer(('localhost', 8000), MyHandler)
print("http://localhost:8000")
server.serve_forever()