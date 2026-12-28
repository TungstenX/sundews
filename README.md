# 🪴 Sundews (`sundews`)

**Sundews** provides a single local API layer for applications on the same machine to interact with synthetic file traps. It features a configurable throttled byte-streaming endpoint designed to trap scanners and automated bots by streaming generated text mimicking requested files (e.g., `GET /.env`, `GET /config.json`) one byte at a time.

---

## 🚀 Architecture Overview

1. **Local IPC/HTTP API Layer:** Built on FastAPI with asynchronous streaming response capabilities.
2. **Config Subsystem (`ConfigManager`):** Reads `config/config.json` and supports dynamic lookup via `config.get(key, default)`. Configures `stream_throttle_delay_seconds` (`X` seconds per byte).
3. **Synthetic Generator:** Emits random, realistic mock file contents (e.g. `.env` credentials, database URLs, JWT tokens) without ever reading files from the server.
4. **Throttled Streaming:** Emits response data byte-by-byte with a configurable delay of `X` seconds per byte.

---

## 🛠️ Quickstart

### Prerequisites
* Python 3.10+
* Linux / POSIX environment

### Installation
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Running the Service
```bash
export PYTHONPATH=src
python3 -m sundews.main
```
The API starts locally at `http://127.0.0.1:8000`.

---

## 📡 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Health check endpoint returning service status. |
| `GET` | `/{filename}` | Streams synthetic file content 1 byte every `X` seconds (e.g. `curl -N http://127.0.0.1:8000/.env`). |

---

## 🧪 Running Automated Tests

```bash
export PYTHONPATH=src
./.venv/bin/pytest tests/
```
All unit tests and end-to-end streaming tests verify 100% pass rate.
