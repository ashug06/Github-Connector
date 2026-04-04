import httpx
from core.config import GITHUB_API


async def get_github_user(access_token: str):
    async with httpx.AsyncClient() as client:
        res = await client.get(
            f"{GITHUB_API}/user",
            headers={"Authorization": f"Bearer {access_token}"}
        )
    return res.json()


async def create_github_issue(owner, repo, token, payload):
    async with httpx.AsyncClient() as client:
        return await client.post(
            f"{GITHUB_API}/repos/{owner}/{repo}/issues",
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json"
            },
            json=payload
        )


async def create_github_pr(owner, repo, token, payload):
    async with httpx.AsyncClient() as client:
        return await client.post(
            f"{GITHUB_API}/repos/{owner}/{repo}/pulls",
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json"
            },
            json=payload
        )