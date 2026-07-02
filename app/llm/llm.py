from google import genai
from google.genai import types

from app.config.settings import settings


class LLMClient:

    def __init__(self):
        print("=" * 60)
        print("Initializing Gemini Client...")
        print("=" * 60)

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = "gemini-2.5-flash"

        print("Gemini Initialized")
        print("Model :", self.model)
        print("=" * 60)

    def generate_backend_code(self, story: dict):

        prompt = f"""
You are a Senior Python Backend Developer.

Generate a production-ready FastAPI backend project only.

User Story

Title:
{story["summary"]}

Description:
{story["description"]}

Return ONLY valid JSON.

Format:

{{
  "files": [
    {{
      "path": "app/main.py",
      "content": "..."
    }}
  ]
}}

Generate ONLY these backend files:

1. requirements.txt
2. .env.example
3. app/main.py
4. app/database.py
5. app/config.py
6. app/models/user.py
7. app/schemas/user.py
8. app/services/auth_service.py
9. app/routes/auth.py
10. app/utils/security.py
11. app/exceptions.py
12. app/__init__.py
13. app/models/__init__.py
14. app/routes/__init__.py
15. app/schemas/__init__.py
16. app/services/__init__.py
17. app/utils/__init__.py

Rules:

- Return ONLY valid JSON.
- Do NOT return markdown.
- Do NOT use ```python.
- Do NOT generate README.md.
- Do NOT generate HTML.
- Do NOT generate CSS.
- Do NOT generate JavaScript.
- Do NOT generate SQL scripts.
- Do NOT generate documentation.
- Do NOT explain anything.
- Do NOT include comments outside the JSON.
- Escape all newline characters correctly.
- Every file must have "path" and "content".
"""

        print("Generating code from Gemini...")

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.2,
                max_output_tokens=8192,
            ),
        )

        return response.text