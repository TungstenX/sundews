import random
import string


def generate_synthetic_env() -> str:
    """Generate random synthetic .env file content."""
    rand_hex = "".join(random.choices(string.hexdigits.lower(), k=32))
    rand_pass = "".join(random.choices(string.ascii_letters + string.digits, k=16))

    lines = [
        "# Sundews Synthetic Environment Configuration",
        "APP_NAME=Sundews_Trap_Service",
        "APP_ENV=production",
        "DEBUG=false",
        f"SECRET_KEY={rand_hex}",
        "DB_HOST=127.0.0.1",
        "DB_PORT=5432",
        "DB_NAME=sundews_db",
        "DB_USER=sundew_admin",
        f"DB_PASSWORD={rand_pass}",
        "REDIS_URL=redis://localhost:6379/0",
        "API_RATE_LIMIT=100",
        "LOG_LEVEL=INFO",
    ]
    return "\n".join(lines) + "\n"


def generate_synthetic_content(path_variable: str) -> str:
    """
    Generate synthetic random text that looks like the requested file path.
    Crucial: Does NOT read files from the server.
    """
    path_lower = path_variable.lower()

    if path_lower.endswith(".env") or path_variable == ".env":
        return generate_synthetic_env()

    if path_lower.endswith(".json"):
        rand_id = random.randint(1000, 9999)
        return (
            f'{{\n  "service": "sundews",\n  "id": {rand_id},\n'
            f'  "status": "active",\n  "synthetic": true\n}}\n'
        )

    if path_lower.endswith(".yaml") or path_lower.endswith(".yml"):
        return (
            "version: '3.8'\nservices:\n  sundews:\n"
            "    image: sundews:latest\n    ports:\n      - '8000:8000'\n"
        )

    # Default fallback synthetic text generator
    rand_str = "".join(random.choices(string.ascii_letters + string.digits, k=24))
    return (
        f"# Synthetic File Output for: {path_variable}\n"
        f"SYNTHETIC_DATA_CHUNK={rand_str}\n"
        f"RECORD_STATUS=PROCESSED\n"
    )
