# 🏛️ Brokkr's Functional Architecture Specification — US-001 Sundews Core

**Project:** Sundews (`sundews`)  
**Author:** Brokkr Keystone (Solutions Architect)  
**Model:** DeepSeek (`deepseek/deepseek-chat`)  
**Status:** Approved  

---

## 📋 Functional Requirements Mapping (`FR-xxx` -> `BR-xxx`)

| Functional Requirement (`FR-ID`) | Parent Business Requirement | Technical Specification |
| :--- | :--- | :--- |
| **`FR-001`** | `BR-001` | **Python Package & Environment Structure:** Layout in `src/sundews/` (`__init__.py`, `config.py`, `generator.py`, `api.py`, `main.py`). `requirements.txt` specifying `fastapi`, `uvicorn`, `pydantic`. |
| **`FR-002`** | `BR-002` | **`ConfigManager` Engine (`src/sundews/config.py`):** Loads `config/config.json` on initialization. Implements `ConfigManager.get(key, default=None)`. Exposes `"stream_throttle_delay_seconds"` (default `0.01` seconds per byte). |
| **`FR-003`** | `BR-003` | **FastAPI Throttled Synthetic Stream Endpoint (`src/sundews/api.py`):** Route `GET /{filename:path}`. Calls `generate_synthetic_file(filename)` to generate mock file content. Async generator yields 1 byte at a time with `await asyncio.sleep(throttle_delay)` using FastAPI `StreamingResponse`. |
