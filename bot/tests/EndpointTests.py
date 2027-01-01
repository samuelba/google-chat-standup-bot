from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

import pytest

import bot.endpoint as endpoint


@pytest.fixture
def certificate_requests(monkeypatch):
    paths = []

    class CertificateHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            paths.append(self.path)
            self.send_response(200)
            self.send_header('Cache-Control', 'public, max-age=3600')
            self.send_header('Content-Length', '2')
            self.end_headers()
            self.wfile.write(b'{}')

    server = HTTPServer(('127.0.0.1', 0), CertificateHandler)
    Thread(target=server.serve_forever, daemon=True).start()
    monkeypatch.setattr(endpoint, 'PUBLIC_CERT_URL_PREFIX', f'http://127.0.0.1:{server.server_port}/')
    yield paths
    server.shutdown()
    server.server_close()


def test_invalid_tokens_are_rejected_without_refetching_certificates(certificate_requests):
    client = endpoint.app.test_client()

    for _ in range(3):
        response = client.post('/api/v1/', json={}, headers={'Authorization': 'Bearer invalid'})
        assert response.status_code == 401

    assert len(certificate_requests) == 1
