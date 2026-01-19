from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate


def generate_restaurant_name(cuisine: str) -> str:
    llm = Ollama(
        model="llama3",
        temperature=0.7
    )

    prompt = PromptTemplate(
        input_variables=["cuisine"],
        template="Suggest a fancy restaurant name for a {cuisine} cuisine."
    )

    prompt_text = prompt.format(cuisine=cuisine)
    return llm.invoke(prompt_text).strip()
