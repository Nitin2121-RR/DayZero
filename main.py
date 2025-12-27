import google.generativeai as genai
from PIL import Image

genai.configure(api_key="AIzaSyAT80w5YMm-024dYl-_bXQ7Zg6znhxqxOE")

img = Image.open("C:/Users/LENOVO/Downloads/Broken-road.jpg")   # PIL Image

model = genai.GenerativeModel("models/gemini-flash-latest")

prompt = """
You are a government issue classifier.

Departments:
- PWD / Municipal
- Sanitation
- Water Supply
- Electricity
- Sewer

Look at the image and return ONLY the department name.
"""

response = model.generate_content([prompt, img])
print(response.text) 