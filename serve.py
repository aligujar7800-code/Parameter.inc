import http.server
import socketserver

PORT = 8000

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Allow CORS
        self.send_header('Access-Control-Allow-Origin', '*')
        # Add COOP and COEP headers if needed for SharedArrayBuffer (some WebAssembly features require this)
        self.send_header('Cross-Origin-Opener-Policy', 'same-origin')
        self.send_header('Cross-Origin-Embedder-Policy', 'require-corp')
        super().end_headers()

# Custom MIME types
Handler = CustomHTTPRequestHandler
Handler.extensions_map.update({
    '.js': 'application/javascript',
    '.wasm': 'application/wasm',
    '.ktx2': 'application/octet-stream',
    '.exr': 'application/octet-stream',
    '.drc': 'application/octet-stream',
    '.woff2': 'font/woff2',
    '.woff': 'font/woff',
})

print(f"Starting server on port {PORT}...")
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving at http://localhost:{PORT}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server.")
        httpd.server_close()
