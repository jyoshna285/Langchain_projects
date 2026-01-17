import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Check if API key is loaded
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("❌ GOOGLE_API_KEY not found! Please set it in the .env file")
    st.stop()
else:
    st.sidebar.success("✅ API Key Loaded")

# Set page config
st.set_page_config(
    page_title="Restaurant Name Generator",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize LangChain LLM
@st.cache_resource
def get_llm():
    """Initialize LLM with caching"""
    try:
        return ChatGoogleGenerativeAI(
            model="gemini-pro",
            temperature=0.7,
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )
    except Exception as e:
        st.error(f"Failed to initialize LLM: {str(e)}")
        return None

# Fallback data for when API quota is exhausted
FALLBACK_RESTAURANTS = {
    "Indian": {
        "name": "Maharaja's Spice Route",
        "menu": ["Samosa", "Paneer Tikka", "Butter Chicken", "Biryani", "Rogan Josh", "Masala Dosa", "Tandoori Naan", "Mango Lassi"]
    },
    "Arabic": {
        "name": "Bab al-Waha",
        "menu": ["Hummus", "Baba Ganoush", "Kebab Kofta", "Shawarma", "Falafel", "Tabbouleh", "Kibbeh", "Baklava"]
    },
    "Mexican": {
        "name": "Corazón de México",
        "menu": ["Guacamole & Chips", "Chile Relleno", "Carne Asada", "Chiles en Nogada", "Enchiladas Verdes", "Pozole", "Street Tacos", "Flan"]
    },
    "Italian": {
        "name": "Bella Notte",
        "menu": ["Bruschetta al Pomodoro", "Caprese Salad", "Pasta Carbonara", "Risotto ai Funghi", "Osso Buco", "Eggplant Parmesan", "Pappardelle al Cinghiale", "Tiramisu"]
    },
    "Chinese": {
        "name": "Golden Dragon Palace",
        "menu": ["Spring Rolls", "Shrimp Wonton Soup", "Kung Pao Chicken", "Peking Duck", "Mapo Tofu", "Lo Mein", "Chow Mein", "Almond Cookies"]
    }
}

# Restaurant Name Generator using LangChain
class RestaurantNameGeneratorLangChain:
    def __init__(self):
        self.llm = get_llm()
        self.cuisines = ["Indian", "Arabic", "Mexican", "Italian", "Chinese"]
        self.output_parser = StrOutputParser()
        self.cache = {}  # Cache results to avoid repeated API calls
        
        # Prompt template for restaurant names
        self.name_template = PromptTemplate(
            input_variables=["cuisine"],
            template="""Generate exactly ONE unique, elegant, and memorable restaurant name for {cuisine} cuisine. 
The name should be culturally inspired and catchy.
Return only the restaurant name, nothing else."""
        )
        
        # Prompt template for menu items
        self.menu_template = PromptTemplate(
            input_variables=["cuisine"],
            template="""Generate exactly 8 authentic {cuisine} dishes for a restaurant menu.
Format each dish on a new line as: Dish Name
Include appetizers, mains, and specialties. 
Return only the dish names, one per line, without numbering or descriptions."""
        )
        
        # Create chains using LCEL (LangChain Expression Language)
        self.name_chain = self.name_template | self.llm | self.output_parser
        self.menu_chain = self.menu_template | self.llm | self.output_parser

    def get_restaurant(self, cuisine):
        """Generate a restaurant name and menu for a specific cuisine"""
        # Check cache first
        if cuisine in self.cache:
            st.info(f"Using cached results for {cuisine}")
            return self.cache[cuisine]
        
        try:
            # Generate restaurant name
            restaurant_name = self.name_chain.invoke({"cuisine": cuisine}).strip()
            
            # Generate menu items
            menu_response = self.menu_chain.invoke({"cuisine": cuisine}).strip()
            menu = [item.strip() for item in menu_response.split('\n') if item.strip()]
            
            # Ensure we have exactly 8 items
            menu = menu[:8]
            
            # Store in cache
            result = (restaurant_name, menu)
            self.cache[cuisine] = result
            
            return result
        except Exception as e:
            # Use fallback data if API fails due to quota
            if "RESOURCE_EXHAUSTED" in str(e) or "429" in str(e):
                st.warning(f"⚠️ API quota exhausted. Using demo data for {cuisine}")
                result = (FALLBACK_RESTAURANTS[cuisine]["name"], FALLBACK_RESTAURANTS[cuisine]["menu"])
                self.cache[cuisine] = result
                return result
            else:
                st.error(f"Error generating content: {str(e)}")
                return None, None

    def get_all_cuisines(self):
        """Get all available cuisines"""
        return self.cuisines


# Initialize session state
if "generator" not in st.session_state:
    st.session_state.generator = RestaurantNameGeneratorLangChain()

# Header
st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h1>Restaurant Name & Menu Generator</h1>
        <p style='font-size: 16px; color: #000;'>Generate unique restaurant names and authentic menus for world cuisines using AI</p>
    </div>
""", unsafe_allow_html=True)

st.divider()

# Sidebar controls
with st.sidebar:
    st.header("Settings")
    mode = st.radio(
        "Choose mode:",
        ["Single Cuisine", "All Cuisines"],
        help="Select whether to view a single cuisine or all cuisines"
    )

# Main content
if mode == "Single Cuisine":
    col1, col2 = st.columns([2, 1])
    
    with col1:
        selected_cuisine = st.selectbox(
            "Select a Cuisine:",
            st.session_state.generator.get_all_cuisines(),
            help="Choose a cuisine to generate a restaurant"
        )
    
    st.divider()
    
    if st.button("Generate Restaurant", use_container_width=True):
        st.session_state.show_loading = True
    
    if st.session_state.get("show_loading", False):
        with st.spinner(f"Generating {selected_cuisine} restaurant..."):
            restaurant_name, menu = st.session_state.generator.get_restaurant(selected_cuisine)
        
        if restaurant_name and menu:
            # Restaurant name section
            st.markdown(f"""
                <div style='padding: 15px; background-color: #f5f5f5; border: 1px solid #000; border-radius: 5px;'>
                    <h2 style='margin: 0; color: #000;'>{restaurant_name}</h2>
                    <p style='margin: 5px 0 0 0; font-size: 14px; color: #000;'>Cuisine: {selected_cuisine}</p>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("")
            
            # Menu section
            st.subheader(f"Menu ({len(menu)} Dishes)")
            
            for i, dish in enumerate(menu, 1):
                st.markdown(f"""
                    <div style='padding: 10px; margin: 8px 0; background-color: #fff; border: 1px solid #000; border-radius: 3px;'>
                        <p style='margin: 0; color: #000; font-size: 15px;'>{i}. {dish}</p>
                    </div>
                """, unsafe_allow_html=True)
            
            st.session_state.show_loading = False

else:  # All Cuisines Mode
    st.subheader("All Available Cuisines")
    st.markdown("Browse through restaurant names and menus from all cuisines")
    
    st.divider()
    
    if st.button("Generate All Restaurants", use_container_width=True):
        st.session_state.show_all = True
    
    if st.session_state.get("show_all", False):
        # Create tabs for each cuisine
        tabs = st.tabs(st.session_state.generator.get_all_cuisines())
        
        for tab, cuisine in zip(tabs, st.session_state.generator.get_all_cuisines()):
            with tab:
                with st.spinner(f"Generating {cuisine} restaurant..."):
                    restaurant_name, menu = st.session_state.generator.get_restaurant(cuisine)
                
                if restaurant_name and menu:
                    st.markdown(f"""
                        <div style='padding: 15px; background-color: #f5f5f5; border: 1px solid #000; border-radius: 5px;'>
                            <h3 style='margin: 0; color: #000;'>{restaurant_name}</h3>
                            <p style='margin: 5px 0 0 0; color: #000;'>Cuisine: {cuisine}</p>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown("")
                    st.markdown(f"**Menu ({len(menu)} Dishes)**")
                    
                    for i, dish in enumerate(menu, 1):
                        st.markdown(f"""
                            <div style='padding: 10px; margin: 8px 0; background-color: #fff; border: 1px solid #000; border-radius: 3px;'>
                                <p style='margin: 0; color: #000; font-size: 15px;'>{i}. {dish}</p>
                            </div>
                        """, unsafe_allow_html=True)
                    
                    st.markdown("")

# Footer
st.divider()
st.markdown("""
    <div style='text-align: center; padding: 20px; color: #000; font-size: 12px;'>
        <p>Restaurant Name & Menu Generator | Powered by Streamlit & LangChain (Google Gemini)</p>
    </div>
""", unsafe_allow_html=True)
