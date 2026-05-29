# Converter API — Platomics Homework Assignment

A lightweight HTTP API that converts numbers between decimal, binary, and hexadecimal formats.
Built with Python + Flask, containerized with Docker, and ready for production on Kubernetes.

---

## 🚀 Quickest Way to Run — GitHub Codespaces (zero install)

1. Click **Code → Codespaces → Create codespace** at the top of this repo
2. Wait ~1 minute for the environment to set up
3. The app starts automatically on port 8080
4. A preview tab opens in your browser — it's live!

No installs, no commands needed.

---

## 🐳 Run Locally with Docker Compose

The only requirement is [Docker Desktop](https://www.docker.com/products/docker-desktop).

```bash
git clone https://github.com/YOUR_USERNAME/platomics-homework
cd platomics-homework
docker compose up --build -d
```

This starts **3 Flask replicas** behind an **NGINX load balancer** on port 8080.
To verify redundancy, stop one replica — the API keeps working:

```bash
docker compose stop app1
curl http://localhost:8080/health  # still OK
```

---

## 📡 API Usage

### Convert a value
```
GET /convert/<value>/<input-format>/<output-format>
```

| Parameter | Valid values |
|---|---|
| `value` | Any number valid in the input format |
| `input-format` | `dec`, `bin`, `hex` |
| `output-format` | `dec`, `bin`, `hex` |

### Examples

```bash
# Decimal to Hex
curl http://localhost:8080/convert/255/dec/hex
# → ff

# Hex to Binary
curl http://localhost:8080/convert/ff/hex/bin
# → 11111111

# Binary to Decimal
curl http://localhost:8080/convert/1010/bin/dec
# → 10

# Health check
curl http://localhost:8080/health
# → OK

# Any other route shows usage guide
curl http://localhost:8080/
```

---

## 🏗️ Project Structure

```
├── .devcontainer/
│   └── devcontainer.json       # GitHub Codespaces auto-setup
├── .github/
│   └── workflows/
│       └── ci-cd.yml           # CI/CD: test → build → deploy
├── tests/
│   └── test_app.py             # 11 pytest test cases
├── app.py                      # Flask application
├── requirements.txt            # Python dependencies
├── Dockerfile                  # python:3.12-slim image
├── docker-compose.yml          # 3 replicas + NGINX load balancer
├── nginx.conf                  # NGINX upstream config
├── k8s-deployment.yaml         # Kubernetes: 3 replicas, rolling updates
└── k8s-service.yaml            # Kubernetes: Service + Ingress
```

---

## 🧪 Running Tests

```bash
pip install flask pytest
pytest tests/ -v
```

11 tests covering all conversion combinations, invalid inputs, health check, and usage guide.

---

## 🏛️ Production Architecture (Part 2)

### Overview

```
Users → DNS (Cloudflare) → TLS → Load Balancer (AWS ALB)
                                        ↓
                          ┌─────────────────────────┐
                          │   Kubernetes Cluster     │
                          │  [App] [App] [App]  ×3  │
                          └─────────────────────────┘
                                        ↓
                          CI/CD: GitHub Actions
                          Observability: Prometheus + Grafana
```


### Redundancy
- **3 replicas** minimum — if one crashes, traffic shifts automatically
- **Rolling updates** — zero downtime deployments (kill 1, start 1)
- **Liveness + readiness probes** on `/health` — unhealthy containers are auto-replaced
- **NGINX / ALB** distributes traffic evenly across all replicas

### CI/CD Pipeline
On every push to `main`:
1. ✅ Run pytest test suite
2. 🐳 Build Docker image and push to GHCR with commit SHA tag
3. ☸️ Apply updated Kubernetes manifests and wait for rollout

---

## 📋 Requirements Checklist

### Part 1 — Coding Challenge
- [x] HTTP API on port 8080
- [x] `GET /convert/<value>/<input-format>/<output-format>`
- [x] Supports `dec`, `bin`, `hex` conversions
- [x] Returns converted value as plaintext
- [x] Usage guide on any other route
- [x] **Bonus:** `/health` endpoint returning `OK`

### Part 2 — Infrastructure
- [x] Application accessible to end-users
- [x] Technologies documented (Docker, Kubernetes, AWS, GitHub Actions)
- [x] Architecture diagram included
- [x] Redundancy measures implemented (3 replicas, rolling updates, health probes)
- [x] **Bonus:** Infrastructure implemented (Docker Compose + Kubernetes manifests + CI/CD pipeline)
