from fastapi import APIRouter, HTTPException
from typing import Any
from adsgeneration.services.llm_client import Llm7IoClient

router = APIRouter(prefix="/models", tags=["models"])

client = Llm7IoClient()


@router.get("/")
def query_models(force_update: bool = False) -> list[str]:
    return client.models(from_cache=not force_update)
