from fastapi import APIRouter

from app.jira.jira_client import JiraClient

router = APIRouter(
    prefix="/jira",
    tags=["Jira"]
)

jira = JiraClient()


@router.get("/story/{story_id}")
def get_story(story_id: str):

    return jira.get_story(story_id)