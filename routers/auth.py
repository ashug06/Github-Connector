from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse
import httpx

from core.config import (
    CLIENT_ID, CLIENT_SECRET,
    GITHUB_AUTH_URL, GITHUB_TOKEN_URL
)
from services.github import get_github_user

router = APIRouter()


@router.get("/login")
async def github_login():
    url = f"{GITHUB_AUTH_URL}?client_id={CLIENT_ID}&scope=repo,user"
    return RedirectResponse(url)


@router.get("/callback")
async def github_callback(code: str):
    async with httpx.AsyncClient() as client:
        token_res = await client.post(
            GITHUB_TOKEN_URL,
            headers={"Accept": "application/json"},
            data={
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
                "code": code,
            },
        )

    token_data = token_res.json()
    access_token = token_data.get("access_token")

    if not access_token:
        raise HTTPException(status_code=400, detail="Auth failed")

    user_data = await get_github_user(access_token)

    return {
        "access_token": access_token,
        "user": {
            "login": user_data["login"],
            "id": user_data["id"],
            "avatar": user_data["avatar_url"]
        }
    }