import streamlit as st
from langchain_community.llms import Ollama # type: ignore
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

FALLBACK_RESTAURANTS = {
    "Indian": {"name": "Spice Route", "menu": ["Butter Chicken", "Biryani", "Paneer Tikka", "Samosa", "Naan", "Dosa", "Tandoori Chicken", "Chole Bhature"]},
    "Arabic": {"name": "Desert Rose", "menu": ["Hummus", "Falafel", "Shawarma", "Tabbouleh", "Kebab", "Fattoush", "Baklava", "Kibbeh"]},
    "Mexican": {"name": "El Mariachi", "menu": ["Tacos", "Enchiladas", "Quesadillas", "Guacamole", "Chiles Rellenos", "Tamales", "Burrito", "Salsa Verde"]},
    "Italian": {"name": "Bella Italia", "menu": ["Pasta Carbonara", "Risotto", "Osso Buco", "Tiramisu", "Panna Cotta", "Arancini", "Gnocchi", "Bruschetta"]},
    "Chinese": {"name": "Golden Dragon", "menu": ["Mapo Tofu", "Kung Pao Chicken", "Fried Rice", "Spring Rolls", "Dim Sum", "Chow Mein", "Sweet and Sour Pork", "Hot Pot"]}
}

@st.cache_resource
def get_ollama_llm(model="llama3.2"):
    """Cached Ollama LLM via LangChain"""
    try:
        return Ollama(model=model, temperature=0.7, base_url="http://localhost:11434")
    except Exception as e:
        st.error(f"Ollama not running: {str(e)}. Run 'ollama serve'")
        return None

class RestaurantNameGeneratorOllama:
    def __init__(self):
        self.llm = get_ollama_llm()
        self.cuisines = ["Indian", "Arabic", "Mexican", "Italian", "Chinese"]
        self.output_parser = StrOutputParser()
        self.cache = {}
        
        # Prompts (same as before)
        self.name_template = PromptTemplate(
            input_variables=["cuisine"],
            template="""Generate exactly ONE unique, elegant restaurant name for {cuisine} cuisine. 
Return only the name, nothing else."""
        )
        self.menu_template = PromptTemplate(
            input_variables=["cuisine"],
            template="""Generate exactly 8 authentic {cuisine} dishes.
One dish name per line. No descriptions or numbers."""
        )
        
        # LCEL Chains
        if self.llm:
            self.name_chain = self.name_template | self.llm | self.output_parser
            self.menu_chain = self.menu_template | self.llm | self.output_parser

    def get_restaurant(self, cuisine):
        if cuisine in self.cache:
            return self.cache[cuisine]
        
        try:
            name = self.name_chain.invoke({"cuisine": cuisine}).strip()
            menu_resp = self.menu_chain.invoke({"cuisine": cuisine}).strip()
            menu = [item.strip() for item in menu_resp.split('\n') if item.strip()][:8]
        except:
            # Fallback
            st.warning("Using demo data")
            name, menu = FALLBACK_RESTAURANTS[cuisine]["name"], FALLBACK_RESTAURANTS[cuisine]["menu"]
        
        result = (name, menu)
        self.cache[cuisine] = result
        return result

# Streamlit UI
st.set_page_config(page_title="Restaurant Name Generator", layout="wide")
st.title("🍽️ Restaurant Name Generator")

generator = RestaurantNameGeneratorOllama()

selected_cuisine = st.selectbox("Select a Cuisine:", generator.cuisines)

if st.button("Generate Restaurant"):
    name, menu = generator.get_restaurant(selected_cuisine)
    st.success(f"**Restaurant Name:** {name}")
    st.write("**Menu Items:**")
    for item in menu:
        st.write(f"• {item}")
