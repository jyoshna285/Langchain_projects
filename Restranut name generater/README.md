# AI Restaurant Name Generator

A Streamlit app that generates fancy restaurant names using a local LLM via Ollama (no API keys required).

## Prerequisites
- Python 3.10+ (recommended)
- Ollama installed and available in PATH: https://ollama.com
- Git (optional, for cloning)

## Setup
```bash
# create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\activate

# install dependencies
pip install -r requirements.txt
```

## Ollama: start service & pull model
```bash
# in one terminal: start the Ollama server
ollama serve

# in another terminal: pull the model used by the app
ollama pull llama3
# (you can swap to a lighter model, e.g., mistral, if desired)
```

## Run the app
```bash
# activate venv if not already active
.\.venv\Scripts\activate

# launch streamlit
streamlit run main.py
```

## Configuration
To use a different model (e.g., `mistral`), edit `langchain_helper.py`:
```python
llm = Ollama(
    model="mistral",
    temperature=0.7
)
```

## Troubleshooting
- **404 OllamaEndpointNotFoundError**: Ensure `ollama serve` is running and the model is pulled (`ollama pull llama3`).
- **Module import issues**: Reinstall/update deps: `pip install --upgrade langchain langchain-community langchain-core streamlit`.
