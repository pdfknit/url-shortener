import pytest
from httpx import AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_create_and_redirect(tmp_path):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # register + login
        await ac.post("/v1/auth/register", json={"email": "u3@example.com", "password": "Secret1234"})
        r = await ac.post("/v1/auth/login", data={"username": "u3@example.com", "password": "Secret1234"},
                          headers={"Content-Type": "application/x-www-form-urlencoded"})
        token = r.json()["access_token"]

        # create link
        r = await ac.post("/v1/links", json={"target_url": "https://example.com"},
                          headers={"Authorization": f"Bearer {token}"})
        link = r.json()
        code = link["short_code"]

        # redirect
        r = await ac.get(f"/{code}", follow_redirects=False)
        assert r.status_code == 302
        assert r.headers["location"] == "https://example.com"
