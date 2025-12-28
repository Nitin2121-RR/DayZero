from PIL import Image
import joblib
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()   

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = joblib.load("model_genai.pkl")
prompt = joblib.load("prompt_genai.pkl")

img = Image.open("C:/Users/LENOVO/Downloads/Broken-road.jpg")
response = model.generate_content([prompt, img])
print(response.text) 