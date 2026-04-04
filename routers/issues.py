from fastapi import APIRouter, Header, HTTPException
from schemas.issue import Issue
from services.github import create_github_issue

router = APIRouter()


@router.post("/{owner}/{repo}/issues")
async def create_issue(
    owner: str,
    repo: str,
    issue: Issue,
    authorization: str = Header(...)
):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid auth header")

    token = authorization.split(" ")[1]

    response = await create_github_issue(
        owner, repo, token,
        {"title": issue.title, "body": issue.body}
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