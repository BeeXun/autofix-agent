from fastapi import APIRouter, Request
from app.services.openai_service import analyze_issue

router = APIRouter(prefix="/webhook", tags=["GitHub Webhook"])


@router.post("/github")
async def github_webhook(request: Request):
    payload = await request.json()

    issue = payload.get("issue", {})
    title = issue.get("title", "")
    body = issue.get("body", "")

    if not title:
        return {"message": "No issue found"}

    result = analyze_issue(title, body)

    return {
        "issue_title": title,
        "ai_fix_suggestion": result
    }