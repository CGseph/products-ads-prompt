import json
import requests
import logging

# Use this for update models list if
# using api.llm7.io

log = logging.getLogger(__name__)


def query_llm_models():
    try:
        response = requests.request(
            method="GET",
            url="https://api.llm7.io/v1/models",
        )

        if response.status_code != 200:
            log.error(f"Service from llm7 api not available. ResponseCode: {response.status_code}")
        else:
            models = json.loads(response.text)

            with open("resources/llm7io_models.json", 'w') as dump_file:
                json.dump(models, dump_file)

            log.info("Models loaded!")

    except Exception as err:
        log.error(f"Error loading models. Exception: {err}")


if __name__ == "__main__":
    query_llm_models()
