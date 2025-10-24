import http.server
import ssl

PORT = 4443
handler = http.server.SimpleHTTPRequestHandler
httpd = http.server.HTTPServer(('localhost', PORT), handler)

# Create SSL context
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="server_cert.pem", keyfile="server_key.pem")

# Wrap the existing socket with the context
httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

print(f"Serveur HTTPS démarré sur https://localhost:{PORT}")
httpd.serve_forever()
