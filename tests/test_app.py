import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


# --- Health check ---
def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.data.strip() == b"OK"


# --- Usage guide on unknown route ---
def test_usage_guide(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"Usage" in r.data


# --- dec to bin ---
def test_dec_to_bin(client):
    r = client.get("/convert/10/dec/bin")
    assert r.status_code == 200
    assert r.data.strip() == b"1010"


# --- dec to hex ---
def test_dec_to_hex(client):
    r = client.get("/convert/255/dec/hex")
    assert r.status_code == 200
    assert r.data.strip() == b"ff"


# --- hex to dec ---
def test_hex_to_dec(client):
    r = client.get("/convert/ff/hex/dec")
    assert r.status_code == 200
    assert r.data.strip() == b"255"


# --- hex to bin ---
def test_hex_to_bin(client):
    r = client.get("/convert/ff/hex/bin")
    assert r.status_code == 200
    assert r.data.strip() == b"11111111"


# --- bin to dec ---
def test_bin_to_dec(client):
    r = client.get("/convert/1010/bin/dec")
    assert r.status_code == 200
    assert r.data.strip() == b"10"


# --- bin to hex ---
def test_bin_to_hex(client):
    r = client.get("/convert/11111111/bin/hex")
    assert r.status_code == 200
    assert r.data.strip() == b"ff"


# --- same format (no-op) ---
def test_dec_to_dec(client):
    r = client.get("/convert/42/dec/dec")
    assert r.status_code == 200
    assert r.data.strip() == b"42"


# --- invalid format ---
def test_invalid_format(client):
    r = client.get("/convert/42/dec/octal")
    assert r.status_code == 400


# --- invalid value for format ---
def test_invalid_value(client):
    r = client.get("/convert/xyz/dec/hex")
    assert r.status_code == 400
