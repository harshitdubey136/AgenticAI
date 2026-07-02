import json
import shutil

from app.jira.jira_client import JiraClient
from app.llm.llm import LLMClient
from app.services.file_writer import FileWriter
from app.git.git_service import GitService


class CodeGenerator:

    def __init__(self):
        self.jira = JiraClient()
        self.llm = LLMClient()
        self.file_writer = FileWriter()
        self.git = GitService()

    def generate(self, story_id):

        # Step 1: Fetch Jira Story
        story = self.jira.get_story(story_id)

        print("\nStory fetched successfully.")
        print(story)

        # Step 2: Generate JSON from Gemini
        response = self.llm.generate_backend_code(story)

        print("\nGemini Response Received.")

        # Step 3: Convert JSON String to Python Dictionary
        try:
            data = json.loads(response)
        except json.JSONDecodeError as e:
            raise Exception(
                f"Invalid JSON returned by Gemini.\n{e}\n\nResponse:\n{response}"
            )

        # Step 4: Create Project Folder & Write Files
        project_path = self.file_writer.write(
            project_name=story["key"],
            files=data["files"]
        )

        print(f"\nProject generated successfully at: {project_path}")

        # Step 5: Commit & Push to Git
        print("\nPushing generated code to Git...")

        branch = self.git.push_story(
            story["key"],
            project_path
        )

        print(f"\nCode pushed successfully to branch: {branch}")

        # Step 6: Delete generated project (optional)
        try:
            shutil.rmtree(project_path)
            print(f"Deleted local generated project: {project_path}")
        except Exception as e:
            print(f"Unable to delete generated project: {e}")

        # Step 7: Return Response
        return {
            "story": story["key"],
            "branch": branch,
            "files_generated": len(data["files"]),
            "git_status": "SUCCESS"
        }