import streamlit as st
import os
from groq import Groq

# Set page configuration
st.set_page_config(
    page_title="Travel Agent AI",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a professional, modern UI
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .stApp {
        background: #0a0e27;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1f3a 0%, #0f1628 100%);
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p {
        color: #e0e6ed;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #ffffff;
        font-weight: 600;
        letter-spacing: -0.02em;
    }
    
    /* Hero Section */
    .hero-container {
        text-align: center;
        padding: 4rem 2rem 3rem;
        max-width: 900px;
        margin: 0 auto;
        animation: fadeInUp 0.8s ease-out;
    }
    
    .hero-badge {
        display: inline-block;
        background: rgba(99, 102, 241, 0.1);
        border: 1px solid rgba(99, 102, 241, 0.3);
        color: #818cf8;
        padding: 0.5rem 1rem;
        border-radius: 50px;
        font-size: 0.875rem;
        font-weight: 500;
        margin-bottom: 1.5rem;
        letter-spacing: 0.5px;
    }
    
    .hero-title {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
        line-height: 1.2;
    }
    
    .hero-subtitle {
        font-size: 1.25rem;
        color: #94a3b8;
        font-weight: 400;
        line-height: 1.6;
        max-width: 600px;
        margin: 0 auto;
    }

    /* Input Container */
    .input-container {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 2.5rem;
        margin-top: 2rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
    }

    /* Input Fields */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 1rem 1.25rem;
        font-size: 1rem;
        color: #ffffff;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        background: rgba(255, 255, 255, 0.08);
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        outline: none;
    }
    
    .stTextInput > div > div > input::placeholder {
        color: #64748b;
    }

    /* Select Boxes */
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        color: #ffffff;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 1rem 2.5rem;
        font-size: 1.1rem;
        font-weight: 600;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        letter-spacing: 0.3px;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.4);
        background: linear-gradient(135deg, #7c8ff5 0%, #8659b3 100%);
    }

    /* Result Cards */
    .result-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 2.5rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.4);
        margin-top: 2rem;
        color: #e0e6ed;
        line-height: 1.8;
        animation: fadeInUp 0.6s ease-out;
    }
    
    .result-card h1, .result-card h2, .result-card h3 {
        color: #ffffff;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    
    .result-card strong {
        color: #a5b4fc;
    }
    
    .result-card ul, .result-card ol {
        margin-left: 1.5rem;
        margin-top: 0.5rem;
    }
    
    .result-card li {
        margin-bottom: 0.75rem;
    }

    /* Feature Grid */
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 1.5rem;
        margin: 3rem 0;
        padding: 0 2rem;
    }
    
    .feature-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        border-color: rgba(102, 126, 234, 0.5);
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.2);
    }
    
    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }
    
    .feature-title {
        color: #ffffff;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .feature-desc {
        color: #94a3b8;
        font-size: 0.95rem;
        line-height: 1.6;
    }

    /* Animations */
    @keyframes fadeInUp {
        0% { 
            opacity: 0; 
            transform: translateY(30px); 
        }
        100% { 
            opacity: 1; 
            transform: translateY(0); 
        }
    }
    
    /* Loading Spinner */
    .stSpinner > div {
        border-color: #667eea !important;
    }
    
    /* Alert Boxes */
    .stAlert {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        color: #e0e6ed;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Configuration
with st.sidebar:
    st.markdown("<div style='text-align: center; padding: 1rem 0;'>", unsafe_allow_html=True)
    st.markdown("# 🌍 Travel AI")
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("### 🔑 API Configuration")
    api_key = st.text_input("Groq API Key", type="password", help="Get your key at console.groq.com", placeholder="Enter your API key")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("### 🤖 Model Settings")
    model = st.selectbox(
        "AI Model",
        ("llama-3.1-8b-instant", "llama-3.3-70b-versatile", "openai/gpt-oss-20b"),
        help="Choose your preferred model"
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("### 🌐 Language")
    language = st.selectbox(
        "Response Language",
        ("English", "Telugu", "Hindi")
    )
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("<p style='text-align: center; color: #94a3b8; font-size: 0.875rem;'>Powered by Groq AI<br>Built with ❤️</p>", unsafe_allow_html=True)

# Main Content
st.markdown("""
<div class="hero-container">
    <div class="hero-badge">✨ AI-Powered Travel Planning</div>
    <h1 class="hero-title">Your Perfect Journey Awaits</h1>
    <p class="hero-subtitle">Discover personalized destinations, hidden gems, and authentic culinary experiences with the power of artificial intelligence.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="feature-grid">
    <div class="feature-card">
        <div class="feature-icon">🗺️</div>
        <div class="feature-title">Smart Recommendations</div>
        <div class="feature-desc">AI-curated destinations based on your preferences</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">🍽️</div>
        <div class="feature-title">Local Cuisine</div>
        <div class="feature-desc">Authentic food experiences you won't find in guides</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">⚡</div>
        <div class="feature-title">Instant Results</div>
        <div class="feature-desc">Get comprehensive travel plans in seconds</div>
    </div>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 3, 1])

with col2:
    st.markdown('<div class="input-container">', unsafe_allow_html=True)
    st.markdown("### 📍 Where would you like to explore?")
    place_name = st.text_input("", placeholder="Enter a city, country, or region (e.g., Paris, Tokyo, Hyderabad)", label_visibility="collapsed")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("🚀 Generate Travel Guide"):
        if not api_key:
            st.error("🔑 Please enter your Groq API Key in the sidebar to continue.")
        elif not place_name:
            st.warning("📍 Please enter a destination name.")
        else:
            try:
              
                client = Groq(api_key=api_key)
                
                prompt = f"""
                You are an expert travel guide and cultural advisor. A traveler is planning a trip to {place_name}. 
                
                Please provide:
                
                1. **Must-Visit Places** (Top 5):
                   - Include both famous landmarks and hidden gems
                   - Provide context about historical/cultural significance
                   - Mention best times to visit
                
                2. **Authentic Local Cuisine** (Top 5):
                   - Traditional dishes that locals actually eat
                   - Where to find the best versions
                   - Any cultural etiquette around the food
                
                Respond in {language} language.
                Use clear headings, make it engaging, informative, and well-structured.
                Include specific details that would help a traveler have an authentic experience.
                """
                
                with st.spinner(f"✨ Crafting your personalized guide for {place_name}..."):
                    chat_completion = client.chat.completions.create(
                        messages=[
                            {
                                "role": "user",
                                "content": prompt,
                            }
                        ],
                        model="llama-3.1-8b-instant",
                        temperature=0.7,
                    )
                    
                    response = chat_completion.choices[0].message.content
                
                st.markdown('</div>', unsafe_allow_html=True) 
                st.markdown(f'<div class="result-card">{response}</div>', unsafe_allow_html=True)
                
            except Exception as e:
                st.markdown('</div>', unsafe_allow_html=True)
                st.error(f"❌ An error occurred: {str(e)}")
    else:
        st.markdown('</div>', unsafe_allow_html=True)  # Close input container if button not clicked


st.markdown("""
<div style="text-align: center; margin-top: 6rem; padding: 2rem 0; border-top: 1px solid rgba(255, 255, 255, 0.05);">
    <p style="color: #64748b; font-size: 0.9rem; margin-bottom: 0.5rem;">
        Powered by Groq AI • Built with Streamlit
    </p>
    <p style="color: #475569; font-size: 0.85rem;">
        © 2025 Travel Agent AI. Explore responsibly.
    </p>
</div>
""", unsafe_allow_html=True)