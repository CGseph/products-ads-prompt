from pydantic import BaseModel, Field
from typing import Any, Literal
from adsgeneration.core.config import settings


class HealthStatus(BaseModel):
    llm_api_status: bool
    llm_api_auth: bool | None = None
    app_running_status: bool


class ImagePromptCreation(BaseModel):
    model: str = settings.DEFAULT_MODEL
    product_data: dict[str, Any] = Field(
        description="Product properties",
        examples=[
            {
                "id": "ZAP-001",
                "name": "Nike Air Max 270",
                "brand": "Nike",
                "price": 129.99,
                "original_price": 149.99,
                "discount_percentage": 13,
                "rating": 4.5,
                "review_count": 128,
                "in_stock": True,
                "sizes": ["US 7", "US 8", "US 9", "US 10"],
                "colors": ["Negro/Rojo", "Blanco/Azul"],
                "category": "Deportivos",
                "tags": ["running", "deportivo", "nike"]
            }
        ]
    )
    extra_context: dict[str, str] = Field(
        description="Extra params to add context, ie: primary color, secondary color, steampunk theme",
        examples=[
            {
                "theme": "steampunk",
                "age": "futuristic"
            },
            {
                "primary_color": "red",
                "secondary_color": "white"
            }
        ]
    )
    max_words: int = Field(default=150, le=150)
    language: Literal["english", "spanish"] = "english"


class ImageGeneration(BaseModel):
    prompt: str = Field(max_length=150,
                        description="Prompt for image generation ai-model.")
    length: int = 512
    width: int = 512
    n: int = Field(default=1, description="Number of images")
