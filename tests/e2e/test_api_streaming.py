import pytest
import time
from httpx import AsyncClient, ASGITransport
from sundews.api import app, config_manager


@pytest.mark.anyio
async def test_api_health_check():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["app"] == "sundews"


@pytest.mark.anyio
async def test_throttled_streaming_env_endpoint():
    # Set a tiny delay for quick automated testing
    original_delay = config_manager.get("stream_throttle_delay_seconds")
    config_manager._config["stream_throttle_delay_seconds"] = 0.001

    try:
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as client:
            start_time = time.time()
            response = await client.get("/.env")
            assert response.status_code == 200
            assert response.headers.get("x-sundews-synthetic") == "true"
            content = response.text
            assert "APP_NAME=Sundews_Trap_Service" in content
            assert "SECRET_KEY=" in content
            assert "DB_PASSWORD=" in content

            # Verify stream elapsed some time due to throttling
            elapsed = time.time() - start_time
            assert elapsed >= 0.01  # Throttled 1 byte per X seconds
    finally:
        config_manager._config["stream_throttle_delay_seconds"] = original_delay


@pytest.mark.anyio
async def test_throttled_streaming_nested_path():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/api/v1/app_settings.json")
        assert response.status_code == 200
        assert "synthetic" in response.text
