import os
import shutil

from git import Repo

from app.config.settings import settings


class GitService:

    def push_story(self, story_id: str, generated_project: str):

        repo_url = (
            f"https://{settings.GITHUB_USERNAME}:"
            f"{settings.GITHUB_TOKEN}"
            f"@github.com/"
            f"{settings.GITHUB_USERNAME}/"
            f"{settings.GITHUB_REPO_NAME}.git"
        )

        # clone_path = os.path.join(
        #     settings.CLONE_BASE_PATH,
        #     settings.GITHUB_REPO_NAME
        # )
        clone_path = os.path.join(
            settings.CLONE_BASE_PATH,
            story_id
        )
                
        # Delete old clone if exists
        if os.path.exists(clone_path):
            shutil.rmtree(clone_path)

        # Clone repository
        repo = Repo.clone_from(repo_url, clone_path)

        # Create feature branch
        branch = f"feature/{story_id}"
        repo.git.checkout("-b", branch)

        # Copy generated code
        for item in os.listdir(generated_project):

            src = os.path.join(generated_project, item)
            dst = os.path.join(clone_path, item)

            if os.path.isdir(src):

                if os.path.exists(dst):
                    shutil.rmtree(dst)

                shutil.copytree(src, dst)

            else:
                shutil.copy2(src, dst)

        # Stage files
        repo.git.add(A=True)

        # Commit
        repo.index.commit(
            f"Generated backend code for {story_id}"
        )

        # Push
        repo.git.push("--set-upstream", "origin", branch)

        return branch