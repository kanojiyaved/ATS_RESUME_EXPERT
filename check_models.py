from dotenv import load_dotenv
load_dotenv()
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

print("=== Checking Available Models ===")
try:
    models = genai.list_models()
    for model in models:
        print(f"\nModel Name: {model.name}")
        print(f"Description: {model.description}")
        print(f"Supported Methods: {model.supported_generation_methods}")
except Exception as e:
    print(f"Error listing models: {e}")
    import traceback
    print(f"Traceback: {traceback.format_exc()}")
