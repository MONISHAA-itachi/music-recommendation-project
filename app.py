import streamlit as st
import os
from dotenv import load_dotenv
import ai_utils
import spotify_api

# Load environment variables from your .env file
load_dotenv()

# Page configuration
st.set_page_config(page_title="VibeSync AI", page_icon="🎵", layout="centered")

st.title("🎵 VibeSync AI")
st.subheader("Your Generative Mood-to-Music Discovery Engine")
st.markdown("Type how you are feeling, what you are doing, or an aesthetic vibe, and let GenAI curate your soundtrack.")

# Bypassing st.secrets entirely to prevent the StreamlitSecretNotFoundError crash
has_gemini = "GEMINI_API_KEY" in os.environ and os.environ["GEMINI_API_KEY"].strip() != ""
has_spotify = "SPOTIFY_CLIENT_ID" in os.environ and os.environ["SPOTIFY_CLIENT_ID"].strip() != ""

with st.sidebar:
    st.header("System Status")
    if has_gemini:
        st.success("🟢 Gemini API: Connected")
    else:
        st.warning("🟡 Gemini API: Demo Mode (Fallback Engaged)")
        
    if has_spotify:
        st.success("🟢 Spotify API: Connected")
    else:
        st.warning("🟡 Spotify API: Simulation Mode Active")
    
    st.markdown("---")
    st.markdown("**Example prompts to try:**")
    st.caption('• "I\'m feeling super relaxed and drinking tea"')
    st.caption('• "Stuck in heavy traffic and getting anxious"')
    st.caption('• "This is what it feels like to be in love"')

# User input text field
user_mood = st.text_input("How's your energy right now?", placeholder="e.g., Late night rainy coding session...")

if st.button("Generate Sound Profile", type="primary"):
    if not user_mood.strip():
        st.error("Please enter a mood or feeling first!")
    else:
        with st.spinner("✨ Gemini is analyzing your vibe and scanning tracks..."):
            # Step 1: AI analysis
            ai_profile = ai_utils.analyze_mood_with_gemini(user_mood)
            
            # Step 2: Fetch tracks matching profile
            recommendations = spotify_api.search_tracks(ai_profile)
            
        # Display Results Header
        st.markdown("### 🎧 Your Custom Vibe Mapping")
        st.info(f"**AI Interpretation:** {ai_profile.get('explanation')}")
        
        # Display metadata tags derived by AI
        genres = ai_profile.get("genres", [])
        if genres:
            cols = st.columns(len(genres))
            for idx, genre in enumerate(genres):
                with cols[idx]:
                    st.markdown(f"`Genre: {genre.title()}`")
                
        st.markdown("---")
        st.markdown("### 🎶 Recommended Tracks")
        
        # Display the target tracks dynamically
        for idx, track in enumerate(recommendations, 1):
            col_icon, col_details = st.columns([0.1, 0.9])
            with col_icon:
                st.markdown("▶️")
            with col_details:
                st.markdown(f"**{track['title']}** — *{track['artist']}*")
                st.markdown(f"[Listen on Spotify]({track['url']})")
            st.markdown("")