import json
import openai
import requests
from typing import Any, List, Dict
from adsgeneration.core.config import settings


class LlmClient:
    context_file: str
    models_file: str
    base_url: str
    api_key: str

    @property
    def _base_context(self) -> List[Dict]:
        with open(f"resources/{self.context_file}.json", "r") as ctx:
            model_ctx = json.loads(ctx.read())
        return model_ctx

    def query(self, *args, **kwargs) -> str:
        raise NotImplemented("This method need implementation per Client")


class Llm7IoClient(LlmClient):
    context_file = "llm7io_context"
    models_file = "llm7io_models"

    def __init__(self):
        self.base_url = settings.LLM_URL
        self.api_key = settings.LLM_API_KEY

        self.client = openai.Client(
            base_url=self.base_url,
            api_key=self.api_key
        )

    def models(self, from_cache: bool = True) -> List[str]:

        if from_cache:
            try:
                with open(f"resources/{self.models_file}.json", "r") as models:
                    return [i["id"] for i in json.loads(models.read())]
            except Exception as e:
                pass

        response = requests.request(
            method="GET",
            url=f"{self.base_url}/models",
        )

        if response.status_code != 200:
            raise ConnectionError(f"Service from llm7 api not available. ResponseCode: {response.status_code}")
        else:
            return [i["id"] for i in json.loads(response.text)]

    def query(self, *args, **kwargs) -> str:

        ctx = self._base_context
        ctx.append(
            {
                "role": "system",
                "content": self._words_limit_lang(kwargs.get("words"), kwargs.get("lang"))
            })

        ctx.append({"role": "user", "content": f"{json.dumps(kwargs.get('args'))}"})

        response = self.client.chat.completions.create(
            model=kwargs.get("model"),
            messages=ctx
        )

        return response.choices[0].message.content

    @staticmethod
    def _words_limit_lang(words: int, lang: str) -> str:
        return f"Result prompt should be less than {words} words in {lang}."

    def image(self, *args, **kwargs):
        # todo Needs implementation upon llm7 release models
        response = self.client.images.generate(
            model="gpt-image-1",
            prompt="Futuristic, blue-forward Nike Air Max 270 advertisement featuring two colorways: deep black with "
                   "red accents and crystal white with electric blue highlights. In-use context: an early-morning "
                   "city run along glossy streets and neon reflections, dynamic motion with two diverse models in "
                   "athletic wear. Close-up emphasis on breathable mesh upper, layered synthetic overlays, "
                   "visible oversized heel air unit, and rugged rubber sole; textures described as sleek, breathable, "
                   "and flexible. Demonstrated features: exceptional cushioning, responsive energy, supportive fit, "
                   "street-style appeal. Realistic setting: mid-stride sprint on a park path merging into a "
                   "cityscape; movement and emotion—focus and determination. Photography style: professional "
                   "commercial with dramatic low angles, natural lighting, shallow depth of field centered on the "
                   "shoe, bold blue ambience, high-detail shot that tells a story of speed, comfort, and futuristic "
                   "performance.",
            quality="auto",
            size="512x512",
            n=1
        )
        print(response)
