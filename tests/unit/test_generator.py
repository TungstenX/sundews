from sundews.generator import generate_synthetic_content, generate_synthetic_env


def test_generate_synthetic_env():
    content = generate_synthetic_env()
    assert "APP_NAME=Sundews_Trap_Service" in content
    assert "SECRET_KEY=" in content
    assert "DB_USER=" in content
    assert "DB_PASSWORD=" in content


def test_generate_synthetic_content_env():
    res = generate_synthetic_content(".env")
    assert "APP_NAME=" in res
    assert "DB_PORT=5432" in res


def test_generate_synthetic_content_json():
    res = generate_synthetic_content("settings.json")
    assert '"service": "sundews"' in res
    assert '"synthetic": true' in res
