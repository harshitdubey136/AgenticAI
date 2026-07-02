from jira import JIRA

from app.config.settings import settings


class JiraClient:

    def __init__(self):
        self.client = JIRA(
            server=settings.JIRA_URL,
            basic_auth=(
                settings.JIRA_EMAIL,
                settings.JIRA_API_TOKEN
            )
        )

    def get_story(self, issue_key: str):

        issue = self.client.issue(issue_key)

        return {
            "key": issue.key,
            "summary": issue.fields.summary,
            "description": issue.fields.description,
            "status": issue.fields.status.name,
            "assignee": str(issue.fields.assignee),
            "reporter": str(issue.fields.reporter)
        }