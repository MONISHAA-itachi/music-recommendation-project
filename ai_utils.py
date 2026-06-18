import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv

# FORCED EXTRA PROTECTION: Manually read the .env file directly inside this script
load_dotenv()

def analyze_mood_with_gemini(user_input: str) -> dict:
    """
    Uses Gemini to translate a text mood into structured search parameters for Spotify.
    Falls back to a local mock dictionary if the API key is missing or fails.
    """
    # Grab the key directly from the freshly loaded environment
    api_key = os.getenv("GEMINI_API_KEY")
    
    # Clean up any accidental trailing spaces or quotation marks from copy-pasting
    if api_key:
        api_key = api_key.strip().replace('"', '').replace("'", "")
    
    fallback_data = {
        "search_keywords": ["chill lounge", "acoustic relaxed"],
        "genres": ["ambient", "indie", "acoustic"],
        "explanation": "Enjoy some relaxing, curated tunes to match your current vibe!"
    }

    if not api_key or "your_actual_gemini" in api_key:
        print("⚠️ Gemini API Key is missing or placeholders were used. Using local fallback dictionary.")
        return fallback_data

    try:
        # Initialize the Google GenAI Client with the sanitized key
        client = genai.Client(api_key=api_key)
        
        prompt = f"""
        You are an expert AI music curator. Analyze the user's mood/input: "{user_input}"
        Translate this feeling into structured music search parameters.
        
        You MUST respond ONLY with a valid JSON object matching this schema:
        {{
            "search_keywords": ["list", "of", "3", "specific", "search", "phrases"],
            "genres": ["up to 3 matching spotify genres like: chill, indie, rock, pop, synthwave, classical"],
            "explanation": "A short, empathetic 1-sentence explanation of why these match."
        }}
        """
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )
        
        return json.loads(response.text)
        
    except Exception as e:
        print(f"Gemini API Error (Falling back): {e}")
        return fallback_data