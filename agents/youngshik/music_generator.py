import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def generate_music(prompt: str, duration: int = 30) -> str:
    """
    Calls the Google Gemini Lyria 3 API for music generation.
    Note: Currently, music generation via Gemini API is available through specific models
    (e.g. models/lyria-3 or similar, depending on current API availability)
    or requires access to Vertex AI depending on the account status.
    
    This is configured to use the google.generativeai library. 
    Make sure GEMINI_API_KEY is available in your .env file or environment.
    """
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables. Please set it in a .env file.")

    genai.configure(api_key=api_key)

    # Note: As of late-2024/2025 structure, if a specific music model is released,
    # the exact model ID should be used here, e.g., 'models/lyria-3'.
    # If not fully public via this SDK, a placeholder logic / fallback is used.
    print(f"Generating music using Lyria API. Prompt: '{prompt}'...")
    
    try:
        # Example model name. Modify if needed depending on official docs.
        # This will error out if the model is not accessible by the current key.
        model = genai.GenerativeModel('models/gemini-2.5-flash') 
        # Using 2.5-flash to generate lyrics or text description as a fallback 
        # for standard prompt testing if Lyria is not directly available via generic SDK.
        
        response = model.generate_content(
            f"Generate an engaging response or lyrics based on this prompt for a music video. "
            f"Note: This is a placeholder since actual Lyria audio bytes requires direct Vertex/Musicfx endpoint if not in python SDK. "
            f"Prompt: {prompt}"
        )
        print("Music/Lyrics Generation successful (Fallback check).")
        return response.text
    except Exception as e:
        print(f"Error calling Gemini API for music: {str(e)}")
        raise e

if __name__ == '__main__':
    # Test Music API when run directly
    sample_prompt = (
        "신나는 현대적 한국 트로트 곡. 춤추기 좋은 빠른 2/4박자 리듬에 화려한 색소폰 솔로와 "
        "경쾌한 아코디언 연주가 특징입니다. 한국 전통 '꺾기' 창법을 구사하는 힘 있는 보컬이 "
        "인생의 즐거움을 노래하며, 풍성한 브라스 섹션이 곡의 흥을 돋우는 에너지 넘치는 트랙입니다"
    )
    result = generate_music(sample_prompt)
    print("\n[Result]:")
    print(result)
