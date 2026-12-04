from fastapi.testclient import TestClient

from app.main import app


def _preflight(origin: str):
    with TestClient(app) as c:
        return c.options("/me/facts", headers={"Origin": origin, "Access-Control-Request-Method": "GET"})


def test_local_frontend_on_any_port_or_127_is_allowed():
    for origin in ["http://localhost:3000", "http://localhost:3001", "http://127.0.0.1:3000"]:
        assert _preflight(origin).headers.get("access-control-allow-origin") == origin


def test_other_origins_are_not_allowed():
    for origin in ["https://evil.example", "http://localhost.evil.example", "http://192.168.1.5:3000"]:
        assert "access-control-allow-origin" not in _preflight(origin).headers
