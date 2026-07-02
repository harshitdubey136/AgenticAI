from fastapi import APIRouter

from app.services.code_generator import CodeGenerator

router = APIRouter(
    prefix="/code",
    tags=["AI Code Generator"]
)

generator = CodeGenerator()


@router.post("/generate/{story_id}")
def generate(story_id: str):

    code = generator.generate(story_id)

    return {
        "story": story_id,
        "generated_code": code
    }