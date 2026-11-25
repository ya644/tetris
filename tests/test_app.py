import asyncio
import importlib.util
from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient

SPEC = importlib.util.spec_from_file_location("tetris_app", Path(__file__).resolve().parents[1] / "app.py")
assert SPEC is not None and SPEC.loader is not None
APP_MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(APP_MODULE)
app = APP_MODULE.app


@pytest.fixture(autouse=True)
def reset_scores():
    APP_MODULE.scores.clear()


async def request(method: str, path: str, body: dict | None = None):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        return await client.request(method, path, json=body)


def test_home_serves_single_page_game():
    response = asyncio.run(request("GET", "/"))
    assert response.status_code == 200
    assert "Neon Blocks" in response.text


def test_scores_can_be_saved_and_listed():
    response = asyncio.run(request("POST", "/api/scores", {"name": "Ada", "score": 1200, "lines": 4}))
    assert response.status_code == 201
    assert response.json()["score"] == 1200
    response = asyncio.run(request("GET", "/api/scores"))
    assert response.status_code == 200
    assert response.json()[0]["name"] == "Ada"
