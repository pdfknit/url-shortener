import pytest
from httpx import AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_register_login_me():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # register
        r = await ac.post("/v1/auth/register", json={"email": "u1@example.com", "password": "Secret1234"})
        assert r.status_code == 201
        user = r.json()
        assert user["email"] == "u1@example.com"

        # login (form)
        r = await ac.post(
            "/v1/auth/login",
            data={"username": "u1@example.com", "password": "Secret1234"},
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        assert r.status_code == 200
        token = r.json()["access_token"]
        assert token

        # me
        r = await ac.get("/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
        assert r.status_code == 200
        me = r.json()
        assert me["email"] == "u1@example.com"
