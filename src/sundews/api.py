import asyncio
from typing import AsyncGenerator
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse

from sundews.config import ConfigManager
from sundews.generator import generate_synthetic_content

app = FastAPI(
    title="Sundews API Layer",
    description="Single API layer for local apps and synthetic throttled file streaming traps",
    version="0.1.0",
)

config_manager = ConfigManager()


async def throttled_byte_stream(content: str, delay_seconds: float) -> AsyncGenerator[bytes, None]:
    """Yield content 1 byte at a time with a delay of delay_seconds between bytes."""
    data = content.encode("utf-8")
    for byte_val in data:
        yield bytes([byte_val])
        if delay_seconds > 0:
            await asyncio.sleep(delay_seconds)


@app.get("/health")
async def health_check():
    """Health status endpoint for local service discovery."""
    return {
        "status": "healthy",
        "app": config_manager.get("app_name", "sundews"),
        "throttle_delay": config_manager.get("stream_throttle_delay_seconds", 0.01),
    }


@app.get("/{filename:path}")
async def stream_file_endpoint(filename: str):
    """
    Stream synthetic random data mimicking the content of the requested filename path.
    Does not read from server disk. Throttled to 1 byte per X seconds.
    """
    if not filename:
        raise HTTPException(status_code=400, detail="Filename path parameter is required")

    delay = float(config_manager.get("stream_throttle_delay_seconds", 0.01))
    synthetic_text = generate_synthetic_content(filename)

    return StreamingResponse(
        throttled_byte_stream(synthetic_text, delay),
        media_type="text/plain; charset=utf-8",
        headers={
            "X-Sundews-Synthetic": "true",
            "X-Sundews-Throttle-Delay": str(delay),
        },
    )
