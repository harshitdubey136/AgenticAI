from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Application
    APP_NAME: str = "Agentic Jira Developer"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # Gemini
    GEMINI_API_KEY: str

    # Jira
    JIRA_URL: str
    JIRA_EMAIL: str
    JIRA_API_TOKEN: str
    
    # Git
    GITHUB_USERNAME: str
    GITHUB_TOKEN: str
    GITHUB_REPO_NAME: str
    CLONE_BASE_PATH: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()