import streamlit as st
import numpy as np
import pickle
from PIL import Image
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="HomePricer | Real Estate Price Prediction",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E3A8A;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #64748B;
        margin-top: 0;
        margin-bottom: 2rem;
    }
    .navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1rem 0;
        margin-bottom: 2rem;
        border-bottom: 1px solid #E2E8F0;
    }
    .nav-links {
        display: flex;
        gap: 2rem;
    }
    .nav-link {
        color: #1E3A8A;
        text-decoration: none;
        font-weight: 500;
        cursor: pointer;
    }
    .nav-link:hover {
        color: #3B82F6;
        text-decoration: underline;
    }
    .logo {
        font-size: 1.5rem;
        font-weight: 700;
        color: #1E3A8A;
        cursor: pointer;
    }
    .card {
        padding: 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        background-color: black;
        margin-bottom: 1rem;
    }
    .prediction-result {
        font-size: 1.8rem;
        font-weight: 600;
        color: #047857;
        margin-top: 1rem;
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #ECFDF5;
        text-align: center;
    }
    .highlight {
        color: #1E3A8A;
        font-weight: 600;
    }
    .feature-section {
        margin-top: 2rem;
    }
    .footer {
        margin-top: 4rem;
        padding-top: 1rem;
        border-top: 1px solid #E2E8F0;
        text-align: center;
        color: #64748B;
        font-size: 0.9rem;
    }
    .features-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 1rem;
    }
    /* Add anchors padding to account for fixed navbar */
    div[id] {
        scroll-margin-top: 5rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state for page navigation
if 'current_section' not in st.session_state:
    st.session_state.current_section = "home"

# Function to handle navigation
def set_section(section_name):
    st.session_state.current_section = section_name
    # Use streamlit's rerun to refresh the page with the new section
    st.rerun()

# Create JavaScript for smooth scrolling navigation
js_code = """
<script>
document.addEventListener('DOMContentLoaded', function() {
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const section = this.getAttribute('data-section');
            window.parent.postMessage({type: 'streamlit:setComponentValue', value: section}, '*');
        });
    });
    
    document.querySelector('.logo').addEventListener('click', function(e) {
        e.preventDefault();
        window.parent.postMessage({type: 'streamlit:setComponentValue', value: 'home'}, '*');
    });
});
</script>
"""

# Function to load model and label encoder
@st.cache_resource
def load_model():
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
    with open("label_encoder.pkl", "rb") as f:
        le = pickle.load(f)
    return model, le

# Load model and encoder
try:
    model, le = load_model()
    locations = list(le.classes_)
    model_loaded = True
except Exception as e:
    st.error(f"Error loading model: {e}")
    model_loaded = False

# Navbar with streamlit components - MODIFIED for single Home option
col1, col2 = st.columns([1, 3])
with col1:
    if st.button("🏡 HomePricer", key="logo_button", use_container_width=True):
        set_section("home")
with col2:
    cols = st.columns(3)
    if cols[0].button("Predict", key="predict_nav", use_container_width=True):
        set_section("predict")
    if cols[1].button("About", key="about_nav", use_container_width=True):
        set_section("about")
    if cols[2].button("Contact", key="contact_nav", use_container_width=True):
        set_section("contact")

st.markdown("<hr>", unsafe_allow_html=True)

# Home/Landing section
def display_landing_page():
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown('<h1 class="main-header">Find Your Dream Home\'s Value</h1>', unsafe_allow_html=True)
        st.markdown('<p class="sub-header">Accurate real estate price predictions powered by advanced machine learning</p>', unsafe_allow_html=True)
        
        st.markdown("""
        <div class="card">
            <h3>Why HomePricer?</h3>
            <p>Our advanced AI algorithm analyzes thousands of property transactions to provide you with the most accurate home price predictions. Whether you're buying, selling, or just curious about property values, HomePricer offers insights you can trust.</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Features or benefits section
        st.markdown('<div class="feature-section">', unsafe_allow_html=True)
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("""
            <div class="card">
                <h4>✨ Precise Predictions</h4>
                <p>Our model is trained on extensive real estate data to provide accurate price estimates.</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div class="card">
                <h4>📊 Data-Driven</h4>
                <p>Make informed decisions backed by comprehensive market analysis.</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col_b:
            st.markdown("""
            <div class="card">
                <h4>🔍 Location Intelligence</h4>
                <p>Understand how location impacts property values in different areas.</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div class="card">
                <h4>💻 Easy to Use</h4>
                <p>Simple interface that provides instant property valuations.</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        # Using a placeholder image for the right column
        st.markdown("""
        <div style="background-color: #F1F5F9; height: 400px; border-radius: 8px; display: flex; align-items: center; justify-content: center;">
            <div style="text-align: center;">
                <div style="font-size: 4rem;">🏡</div>
                <div style="margin-top: 1rem; color: black; font-weight: 500;">HomePricer</div>
                <div style="margin-top: 0.5rem; color: black;">Your AI Real Estate Assistant</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # CTA to prediction section
        st.markdown('<div style="margin-top: 2rem;">', unsafe_allow_html=True)
        if st.button("Get Started with Prediction", type="primary", use_container_width=True):
            set_section("predict")
        st.markdown('</div>', unsafe_allow_html=True)

# Prediction section
def display_prediction_page():
    st.markdown('<div id="predict"></div>', unsafe_allow_html=True)
    st.markdown('<h2>🏡 House Price Prediction</h2>', unsafe_allow_html=True)
    st.markdown('<p>Fill in the details below to get an estimated price for your property.</p>', unsafe_allow_html=True)
    
    # Create a card for the prediction form
    st.markdown('<div class="card">', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        location = st.selectbox("📍 Select Location", locations)
        total_sqft = st.number_input("📐 Total Square Feet", min_value=300, max_value=10000, value=1000)
    
    with col2:
        # Fixed the labels here (they were swapped in the original code)
        bhk = st.slider("🛏️ Number of Bathrooms", 1, 10, 2)
        bath = st.slider("🚿 Number of Bedrooms (BHK)", 1, 10, 2)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Prediction button with enhanced styling
    predict_col1, predict_col2, predict_col3 = st.columns([1, 2, 1])
    with predict_col2:
        predict_clicked = st.button("Calculate Property Value", type="primary", use_container_width=True)
    
    # Display prediction result
    if predict_clicked:
        try:
            with st.spinner("Calculating property value..."):
                # Add slight delay for better UX
                import time
                time.sleep(0.5)
                
                location_encoded = le.transform([location])[0]
                features = np.array([[location_encoded, total_sqft, bath, bhk]])
                prediction = model.predict(features)[0]
                
                # Format prediction with thousand separators
                formatted_prediction = f"{prediction:.2f}".replace('.', ',')
                parts = formatted_prediction.split(',')
                if len(parts[0]) > 3:
                    parts[0] = ','.join([parts[0][:-3], parts[0][-3:]])
                formatted_prediction = ','.join(parts)
                
                st.markdown(f"""
                <div class="prediction-result">
                    🏷️ Estimated Price: ₹ {formatted_prediction} Lakhs
                </div>
                """, unsafe_allow_html=True)
                
                # Additional insights
                st.markdown("""
                <div style="margin-top: 1.5rem;">
                    <h4>What factors influenced this prediction?</h4>
                    <ul>
                        <li><span class="highlight">Location:</span> Prime areas typically command higher prices</li>
                        <li><span class="highlight">Size:</span> Larger properties generally cost more per square foot</li>
                        <li><span class="highlight">Amenities:</span> More bedrooms and bathrooms increase property value</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
                
        except Exception as e:
            st.error(f"Something went wrong with the prediction: {e}")

# About section
def display_about_section():
    st.markdown('<div id="about"></div>', unsafe_allow_html=True)
    st.markdown('<h2>About HomePricer</h2>', unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
        <p>HomePricer is a cutting-edge real estate price prediction tool powered by machine learning. Our model is trained on extensive property data to provide accurate price estimates based on location, size, and amenities.</p>
        
        <p>How our prediction works:</p>
        <ol>
            <li>Our algorithm analyzes historical property transaction data</li>
            <li>It identifies patterns between property features and prices</li>
            <li>The model generates predictions based on the input parameters you provide</li>
        </ol>
        
        <p>While we strive for accuracy, please note that predictions should be used as estimates only and actual property values may vary based on market conditions and other factors not captured by our model.</p>
    </div>
    """, unsafe_allow_html=True)

# Contact section
def display_contact_section():
    st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
    st.markdown('<h2>Contact Us</h2>', unsafe_allow_html=True)
    
    contact_col1, contact_col2 = st.columns(2)
    
    with contact_col1:
        st.markdown("""
        <div class="card">
            <h4>Have questions or feedback?</h4>
            <p>We'd love to hear from you! Fill out the form or reach out via the contact methods below.</p>
            <p><strong>Email:</strong> info@homepricer.ai</p>
            <p><strong>Phone:</strong> +91 123-456-7890</p>
        </div>
        """, unsafe_allow_html=True)
    
    with contact_col2:
        with st.form("contact_form"):
            st.text_input("Name")
            st.text_input("Email")
            st.text_area("Message")
            st.form_submit_button("Send Message")

# Footer
def display_footer():
    st.markdown("""
    <div class="footer">
        <p>© 2025 HomePricer | Real Estate Price Prediction Tool | All Rights Reserved</p>
        <p>Made with ❤️ using Python and Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

# Display ONLY the selected section based on current_section
if st.session_state.current_section == "home":
    display_landing_page()
elif st.session_state.current_section == "predict":
    display_prediction_page()
elif st.session_state.current_section == "about":
    display_about_section()
elif st.session_state.current_section == "contact":
    display_contact_section()

# Always show the footer
display_footer()