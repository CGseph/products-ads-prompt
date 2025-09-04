from fastapi import APIRouter, HTTPException
from adsgeneration.models import ImagePromptCreation
from adsgeneration.services.llm_client import Llm7IoClient

router = APIRouter(prefix="/products", tags=["products"])

client = Llm7IoClient()


@router.post(
    "/text"
)
def prompt_for_image(data: ImagePromptCreation):
    priority_args = {f"priority_{key}": value for key, value in data.extra_context.items()}

    kwargs = {
        "model": data.model,
        "words": data.max_words,
        "lang": data.language,
        "args": data.product_data | priority_args
    }

    return client.query(**kwargs)


@router.post(
    "/image"
)
def image_generation():

    return "Not Implemented"
