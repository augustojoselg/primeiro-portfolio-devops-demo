"""API de demonstração com saúde e métricas."""

import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock


class App(BaseHTTPRequestHandler):
    """Responde sem depender de banco ou serviços externos."""

    requests = 0
    lock = Lock()

    def do_GET(self):
        # Protege o contador durante requisições concorrentes.
        with self.lock:
            if self.path == "/":
                App.requests += 1
            count = App.requests

        if self.path == "/metrics":
            body = (
                "# HELP demo_requests_total Acessos ao endpoint principal.\n"
                "# TYPE demo_requests_total counter\n"
                f"demo_requests_total {count}\n"
            ).encode()
            self.reply(HTTPStatus.OK, "text/plain; version=0.0.4", body)
        elif self.path in {"/", "/healthz"}:
            self.reply(HTTPStatus.OK, "application/json", json.dumps({"status": "ok"}).encode())
        else:
            self.reply(HTTPStatus.NOT_FOUND, "application/json", b'{"erro":"rota nao encontrada"}')

    def reply(self, status, content_type, body):
        # O tipo e o tamanho permitem ao cliente interpretar a resposta.
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("0.0.0.0", 8000), App) as server:
        server.serve_forever()
