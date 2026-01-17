import streamlit as st
import random

# Set page config
st.set_page_config(
    page_title="🍽️ Restaurant Name Generator",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Restaurant Name Generator and Menu Creator
class RestaurantNameGenerator:
    def __init__(self):
        self.restaurants = {
            "Indian": {
                "names": [
                    "Maharaja's Spice Route",
                    "Namaste Kitchen",
                    "Taj Flavors",
                    "Curry & Heritage",
                    "Saffron Dynasty"
                ],
                "menu": [
                    "Samosa",
                    "Paneer Tikka",
                    "Butter Chicken",
                    "Biryani",
                    "Rogan Josh",
                    "Masala Dosa",
                    "Tandoori Naan",
                    "Mango Lassi"
                ]
            },
            "Arabic": {
                "names": [
                    "Bab al-Waha",
                    "Desert Rose Restaurant",
                    "Al-Reef's Table",
                    "Levantine Garden",
                    "Spice of the Levant"
                ],
                "menu": [
                    "Hummus",
                    "Baba Ganoush",
                    "Kebab Kofta",
                    "Shawarma",
                    "Falafel",
                    "Tabbouleh",
                    "Kibbeh",
                    "Baklava"
                ]
            },
            "Mexican": {
                "names": [
                    "Corazón de México",
                    "Casa Fuego",
                    "El Mercado Fiesta",
                    "Aztec Heritage",
                    "Fiesta del Sabor"
                ],
                "menu": [
                    "Guacamole & Chips",
                    "Chile Relleno",
                    "Carne Asada",
                    "Chiles en Nogada",
                    "Enchiladas Verdes",
                    "Pozole",
                    "Street Tacos",
                    "Flan"
                ]
            },
            "Italian": {
                "names": [
                    "Bella Notte",
                    "Trattoria Amore",
                    "Villa Toscana",
                    "Campanile Dorato",
                    "Dolce Vita"
                ],
                "menu": [
                    "Bruschetta al Pomodoro",
                    "Caprese Salad",
                    "Pasta Carbonara",
                    "Risotto ai Funghi",
                    "Osso Buco",
                    "Eggplant Parmesan",
                    "Pappardelle al Cinghiale",
                    "Tiramisu"
                ]
            },
            "Chinese": {
                "names": [
                    "Golden Dragon Palace",
                    "Jade Garden",
                    "Dynasty of Taste",
                    "Great Wall Restaurant",
                    "Mandarin Essence"
                ],
                "menu": [
                    "Spring Rolls",
                    "Shrimp Wonton Soup",
                    "Kung Pao Chicken",
                    "Peking Duck",
                    "Mapo Tofu",
                    "Lo Mein",
                    "Chow Mein",
                    "Almond Cookies"
                ]
            }
        }

    def get_restaurant(self, cuisine):
        """Get a restaurant name for a specific cuisine"""
        if cuisine not in self.restaurants:
            return None, None
        
        restaurant_name = self.restaurants[cuisine]["names"][0]
        menu = self.restaurants[cuisine]["menu"]
        return restaurant_name, menu

    def get_all_cuisines(self):
        """Get all available cuisines"""
        return list(self.restaurants.keys())


# Initialize session state
if "generator" not in st.session_state:
    st.session_state.generator = RestaurantNameGenerator()

# Header
st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h1>Restaurant Name & Menu Generator</h1>
        <p style='font-size: 16px; color: #000;'>Generate unique restaurant names and authentic menus for world cuisines</p>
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
    
    # Generate and display restaurant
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

else:  # All Cuisines Mode
    st.subheader("All Available Cuisines")
    st.markdown("Browse through restaurant names and menus from all cuisines")
    
    st.divider()
    
    # Create tabs for each cuisine
    tabs = st.tabs(st.session_state.generator.get_all_cuisines())
    
    for tab, cuisine in zip(tabs, st.session_state.generator.get_all_cuisines()):
        with tab:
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
        <p>Restaurant Name & Menu Generator | Powered by Streamlit</p>
    </div>
""", unsafe_allow_html=True)
