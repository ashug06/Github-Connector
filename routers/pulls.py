from fastapi import APIRouter, Header, HTTPException
from schemas.pr import PRCreate
from services.github import create_github_pr

router = APIRouter()


@router.post("/{owner}/{repo}/pulls")
async def create_pull_request(
    owner: str,
    repo: str,
    pr: PRCreate,
    authorization: str = Header(...)
):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid auth header")

    token = authorization.split(" ")[1]

    response = await create_github_pr(
        owner, repo, token,
        {
            "title": pr.title,
            "head": pr.head,
            "base": pr.base,
            "body": pr.body
        }
    )

    if response.status_code != 201:
        raise HTTPException(status_code=response.status_code, detail=response.json())

    data = response.json()

    return {
        "id": data["id"],
        "title": data["title"],
        "url": data["html_url"],
        "state": data["state"]
    }