# 📜 Bofur's Business Requirements Document — US-001 Sundews Core Architecture

**Project:** Sundews (`sundews`)  
**Author:** Bofur Quill-Scribe (Business Analyst)  
**Model:** DeepSeek (`deepseek/deepseek-chat`)  
**Status:** Approved  

---

## 🗂️ User Story & Business Requirements

### US-001: Initial Python Project, Config Subsystem & Throttled Synthetic Stream API
* **BR-001 (Initial Python Project Layout):** Establish a clean Python project layout under `src/sundews/`, `config/`, and `tests/`, including `requirements.txt`, `pyproject.toml`, and package metadata.
* **BR-002 (Configuration Subsystem):** Implement a `ConfigManager` class that parses configuration items from a file source (`config/config.json`). Provide a `get(key, default=None)` method to retrieve values, including the stream throttling interval `X` seconds stored under `stream_throttle_delay_seconds`.
* **BR-003 (Throttled Synthetic Text Streaming API Endpoint):** Expose an API layer with a path-variable endpoint (e.g. `GET /{filename}`, such as `GET /.env`). Do NOT read real server files; instead, generate synthetic text mimicking the requested file type and stream it 1 byte at a time, throttled by `X` seconds per byte as specified by `ConfigManager`.
