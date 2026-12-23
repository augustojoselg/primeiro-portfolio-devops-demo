"""Exercita o manipulador HTTP em memória, sem depender de portas."""

from io import BytesIO
from unittest import TestCase

from app import App


class Request:
    """Fornece ao servidor os mesmos streams de uma conexão HTTP."""

    def __init__(self, path):
        self.source = BytesIO(f"GET {path} HTTP/1.1\r\nHost: teste\r\n\r\n".encode())
        self.result = BytesIO()

    def makefile(self, mode, _size):
        return self.source

    def sendall(self, data):
        self.result.write(data)


class AppTest(TestCase):
    def request(self, path):
        connection = Request(path)
        App(connection, ("127.0.0.1", 0), None)
        return connection.result.getvalue()

    def test_saude_metricas_e_rota_inexistente(self):
        App.requests = 0
        self.assertIn(b"200 OK", self.request("/healthz"))
        self.assertIn(b'{"status": "ok"}', self.request("/"))
        self.assertIn(b"demo_requests_total 1", self.request("/metrics"))
        self.assertIn(b"404 Not Found", self.request("/inexistente"))
        self.assertIn(b"rota nao encontrada", self.request("/inexistente"))
        self.assertIn(b"200 OK", self.request("/inexistente"))
