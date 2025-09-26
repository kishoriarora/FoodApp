import streamlit as st
import time
from datetime import datetime
import random

# Page config
st.set_page_config(
    page_title="FoodieApp",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
<style>
    /* Main app styling */
    .stApp {
        background: linear-gradient(135deg, #FFF8E1 0%, #FFE0B2 100%);
    }
    
    /* Splash screen */
    .splash-container {
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        background: linear-gradient(135deg, #FFB74D 0%, #FF9800 100%);
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        z-index: 9999;
    }
    
    .logo-text {
        font-size: 72px;
        font-weight: bold;
        color: white;
        text-shadow: 4px 4px 8px rgba(0,0,0,0.2);
        animation: pulse 1.5s infinite;
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
    
    /* Bottom navigation */
    .bottom-nav {
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        background: linear-gradient(to right, #FF6B35, #F7931E);
        padding: 10px 0;
        box-shadow: 0 -4px 15px rgba(0,0,0,0.15);
        z-index: 1000;
        border-radius: 20px 20px 0 0;
    }
    
    .nav-container {
        display: flex;
        justify-content: space-around;
        align-items: center;
        max-width: 500px;
        margin: 0 auto;
    }
    
    .nav-item {
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 8px 20px;
        cursor: pointer;
        transition: all 0.3s;
        border-radius: 15px;
    }
    
    .nav-item:hover {
        background: rgba(255,255,255,0.2);
        transform: translateY(-2px);
    }
    
    .nav-item.active {
        background: rgba(255,255,255,0.3);
    }
    
    .nav-icon {
        font-size: 24px;
        margin-bottom: 4px;
    }
    
    .nav-text {
        font-size: 12px;
        color: white;
        font-weight: 600;
    }
    
    /* Reels container */
    .reel-container {
        background: white;
        border-radius: 20px;
        padding: 20px;
        margin: 15px 0 100px 0;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        transition: transform 0.3s;
    }
    
    .reel-container:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 35px rgba(0,0,0,0.15);
    }
    
    .reel-header {
        display: flex;
        align-items: center;
        margin-bottom: 15px;
        padding-bottom: 10px;
        border-bottom: 2px solid #FFE0B2;
    }
    
    .reel-avatar {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        background: linear-gradient(135deg, #FF6B35, #F7931E);
        margin-right: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
    }
    
    .reel-username {
        font-weight: bold;
        color: #333;
    }
    
    .reel-video {
        width: 100%;
        height: 500px;
        background: linear-gradient(135deg, #FFE0B2, #FFCC80);
        border-radius: 15px;
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
        overflow: hidden;
    }
    
    .reel-actions {
        display: flex;
        justify-content: space-around;
        margin-top: 15px;
        padding-top: 15px;
        border-top: 1px solid #FFE0B2;
    }
    
    .action-btn {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 8px 16px;
        border-radius: 20px;
        background: #FFF3E0;
        transition: all 0.3s;
        cursor: pointer;
    }
    
    .action-btn:hover {
        background: #FFE0B2;
        transform: scale(1.05);
    }
    
    /* States grid */
    .state-card {
        background: white;
        border-radius: 20px;
        padding: 30px;
        text-align: center;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        transition: all 0.3s;
        cursor: pointer;
        border: 3px solid transparent;
        background-image: linear-gradient(white, white), 
                          linear-gradient(135deg, #FF6B35, #F7931E);
        background-origin: border-box;
        background-clip: content-box, border-box;
    }
    
    .state-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 10px 35px rgba(0,0,0,0.2);
    }
    
    .state-icon {
        font-size: 48px;
        margin-bottom: 15px;
    }
    
    .state-name {
        font-size: 24px;
        font-weight: bold;
        color: #333;
        margin-bottom: 8px;
    }
    
    .state-dishes {
        color: #666;
        font-size: 14px;
    }
    
    /* Profile page */
    .profile-header {
        background: white;
        border-radius: 20px;
        padding: 30px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        margin-bottom: 30px;
    }
    
    .profile-info {
        display: flex;
        align-items: center;
        gap: 30px;
        margin-bottom: 20px;
    }
    
    .profile-avatar {
        width: 100px;
        height: 100px;
        border-radius: 50%;
        background: linear-gradient(135deg, #FF6B35, #F7931E);
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 36px;
        font-weight: bold;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    
    .profile-stats {
        display: flex;
        gap: 40px;
        margin: 20px 0;
        padding: 20px 0;
        border-top: 1px solid #FFE0B2;
        border-bottom: 1px solid #FFE0B2;
    }
    
    .stat-item {
        text-align: center;
    }
    
    .stat-number {
        font-size: 24px;
        font-weight: bold;
        color: #FF6B35;
    }
    
    .stat-label {
        color: #666;
        font-size: 14px;
    }
    
    .grid-item {
        background: linear-gradient(135deg, #FFE0B2, #FFCC80);
        border-radius: 15px;
        aspect-ratio: 1;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24px;
        transition: all 0.3s;
        cursor: pointer;
        position: relative;
        overflow: hidden;
    }
    
    .grid-item:hover {
        transform: scale(1.05);
        box-shadow: 0 8px 25px rgba(0,0,0,0.2);
    }
    
    .grid-item::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: rgba(0,0,0,0.3);
        opacity: 0;
        transition: opacity 0.3s;
    }
    
    .grid-item:hover::before {
        opacity: 1;
    }
    
    /* Page title */
    .page-title {
        font-size: 32px;
        font-weight: bold;
        color: #FF6B35;
        text-align: center;
        margin: 20px 0 30px 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Content padding for bottom nav */
    .main-content {
        padding-bottom: 100px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'show_splash' not in st.session_state:
    st.session_state.show_splash = True
    st.session_state.splash_start = time.time()

if 'current_page' not in st.session_state:
    st.session_state.current_page = 'reels'

# Splash screen logic
if st.session_state.show_splash:
    if time.time() - st.session_state.splash_start < 2.5:
        st.markdown("""
        <div class="splash-container">
            <div class="logo-text">🍔 FoodieApp</div>
        </div>
        """, unsafe_allow_html=True)
        time.sleep(0.1)
        st.rerun()
    else:
        st.session_state.show_splash = False
        st.rerun()

# Main app content
def show_reels_page():
    st.markdown('<div class="page-title">🎬 Food Reels</div>', unsafe_allow_html=True)
    
    # Create two columns for reels
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        # Reel 1
        st.markdown("""
        <div class="reel-container">
            <div class="reel-header">
                <div class="reel-avatar">👨‍🍳</div>
                <div>
                    <div class="reel-username">@masterchef_india</div>
                    <div style="color: #999; font-size: 12px;">Mumbai, Maharashtra</div>
                </div>
            </div>
            <div class="reel-video">
                <div style="text-align: center;">
                    <div style="font-size: 80px;">🍛</div>
                    <h3 style="color: #FF6B35;">Butter Chicken Recipe</h3>
                    <p style="color: #666;">Tap to play video</p>
                    <div style="margin-top: 20px; font-size: 48px;">▶️</div>
                </div>
            </div>
            <div class="reel-actions">
                <div class="action-btn">❤️ 1.2K</div>
                <div class="action-btn">💬 89</div>
                <div class="action-btn">📤 Share</div>
                <div class="action-btn">🔖 Save</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Reel 2
        st.markdown("""
        <div class="reel-container">
            <div class="reel-header">
                <div class="reel-avatar">👩‍🍳</div>
                <div>
                    <div class="reel-username">@desi_foodie</div>
                    <div style="color: #999; font-size: 12px;">Jaipur, Rajasthan</div>
                </div>
            </div>
            <div class="reel-video">
                <div style="text-align: center;">
                    <div style="font-size: 80px;">🥘</div>
                    <h3 style="color: #FF6B35;">Rajasthani Thali Special</h3>
                    <p style="color: #666;">Tap to play video</p>
                    <div style="margin-top: 20px; font-size: 48px;">▶️</div>
                </div>
            </div>
            <div class="reel-actions">
                <div class="action-btn">❤️ 3.5K</div>
                <div class="action-btn">💬 245</div>
                <div class="action-btn">📤 Share</div>
                <div class="action-btn">🔖 Save</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

def show_states_page():
    st.markdown('<div class="page-title">🗺️ Explore States</div>', unsafe_allow_html=True)
    
    # Create grid layout for states
    col1, col2 = st.columns(2)
    
    states_data = [
        ("Rajasthan", "🏜️", "Dal Baati, Ghewar"),
        ("Gujarat", "🏛️", "Dhokla, Khandvi"),
        ("Maharashtra", "🌊", "Vada Pav, Misal"),
        ("Punjab", "🌾", "Makki Roti, Lassi")
    ]
    
    for i, (state, icon, dishes) in enumerate(states_data):
        with col1 if i % 2 == 0 else col2:
            st.markdown(f"""
            <div class="state-card">
                <div class="state-icon">{icon}</div>
                <div class="state-name">{state}</div>
                <div class="state-dishes">Famous: {dishes}</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

def show_profile_page():
    st.markdown('<div class="page-title">👤 Profile</div>', unsafe_allow_html=True)
    
    # Profile header
    st.markdown("""
    <div class="profile-header">
        <div class="profile-info">
            <div class="profile-avatar">JD</div>
            <div>
                <h2 style="margin: 0; color: #333;">John Doe</h2>
                <p style="color: #666; margin: 5px 0;">@johndoe_foodie</p>
                <p style="color: #999; font-size: 14px;">🍴 Food Explorer | 📍 India</p>
            </div>
        </div>
        
        <div class="profile-stats">
            <div class="stat-item">
                <div class="stat-number">24</div>
                <div class="stat-label">Posts</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">1.5K</div>
                <div class="stat-label">Followers</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">523</div>
                <div class="stat-label">Following</div>
            </div>
        </div>
        
        <p style="color: #666; line-height: 1.6;">
        🎯 Passionate about authentic Indian cuisine<br>
        📸 Sharing food stories from across India<br>
        ✨ DM for collaborations
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Posts grid
    st.markdown("<h3 style='color: #FF6B35; margin-top: 30px;'>📱 My Food Reels</h3>", unsafe_allow_html=True)
    
    cols = st.columns(3)
    food_emojis = ["🍛", "🥘", "🍲", "🍜", "🥗", "🍔"]
    
    for i in range(6):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="grid-item">
                <span style="font-size: 48px; z-index: 1; position: relative;">{food_emojis[i]}</span>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

# Main content area
st.markdown('<div class="main-content">', unsafe_allow_html=True)

# Display current page
if st.session_state.current_page == 'reels':
    show_reels_page()
elif st.session_state.current_page == 'states':
    show_states_page()
elif st.session_state.current_page == 'profile':
    show_profile_page()

st.markdown('</div>', unsafe_allow_html=True)

# Bottom navigation
nav_html = f"""
<div class="bottom-nav">
    <div class="nav-container">
        <div class="nav-item {'active' if st.session_state.current_page == 'reels' else ''}" onclick="window.location.href='?page=reels'">
            <div class="nav-icon">🎬</div>
            <div class="nav-text">Reels</div>
        </div>
        <div class="nav-item {'active' if st.session_state.current_page == 'states' else ''}" onclick="window.location.href='?page=states'">
            <div class="nav-icon">🗺️</div>
            <div class="nav-text">States</div>
        </div>
        <div class="nav-item {'active' if st.session_state.current_page == 'profile' else ''}" onclick="window.location.href='?page=profile'">
            <div class="nav-icon">👤</div>
            <div class="nav-text">Profile</div>
        </div>
    </div>
</div>
"""
st.markdown(nav_html, unsafe_allow_html=True)

# Handle navigation through query params
query_params = st.query_params
if 'page' in query_params:
    page = query_params['page']
    if page in ['reels', 'states', 'profile']:
        if st.session_state.current_page != page:
            st.session_state.current_page = page
            st.rerun()