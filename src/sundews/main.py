import uvicorn
from sundews.api import app, config_manager


def run():
    host = config_manager.get("host", "127.0.0.1")
    port = int(config_manager.get("port", 8000))
    print(f"Starting Sundews API on http://{host}:{port} ...")
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    run()
