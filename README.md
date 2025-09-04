# ads-generation

API for images ads generation

## Usage:
### Clone repository
```shell
    git clone git@github.com:CGseph/products-ads-prompt.git
```

### Install dependecnies
```shell
    make install
```

### Configure enviroment.
Edit config/.env file.

```properties
PROJECT_NAME=AdsImageGenerationPrompt

# Use local, staging, production
ENVIRONMENT=local

# Settings for llm apis
LLM_URL="https://api.llm7.io/v1"
LLM_API_KEY="unused"
DEFAULT_MODEL="gpt-5-nano-2025-08-07"
```

## Running
### development mode
```shell
    make dev
```
### production mode
```shell
    make run
```

## Build package
```shell
    make build
```

output files will be located at **_dist/_**

## Extras

### Save local json with available models in [llm7.io](https://api.llm7.io/v1/models)
```shell
    make load_models
```
output file at **_resources/_**