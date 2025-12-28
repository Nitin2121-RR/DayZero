import google.generativeai as genai
from PIL import Image
import joblib
genai.configure(api_key="AIzaSyBL2L9jQhC7Gp4ersC2ZGSxpTEf4H3kN2Y")

img = Image.open("C:/Users/LENOVO/Downloads/Broken-road.jpg")   # PIL Image

model = genai.GenerativeModel("models/gemini-flash-latest") 
joblib.dump(model, "model_genai.pkl") 
prompt = """
[
  {
    "department": "Public Works Department (PWD)",
    "categories": [
      {
        "id": "pothole",
        "label": "Pothole / Road Damage",
        "severity_default": 7,
        "icon": "pickaxe",
        "description": "Physical damage to the road surface, including deep pits or broken asphalt."
      },
      {
        "id": "manhole",
        "label": "Open/Damaged Manhole",
        "severity_default": 10,
        "icon": "circle-dot",
        "description": "Missing or broken manhole covers posing a fall hazard."
      },
      {
        "id": "footpath",
        "label": "Broken Footpath/Pavement",
        "severity_default": 4,
        "icon": "footprints",
        "description": "Damage to pedestrian walkways, loose tiles, or uneven surfaces."
      },
      {
        "id": "road_markings",
        "label": "Faded Road Markings",
        "severity_default": 3,
        "icon": "brush",
        "description": "Invisible zebra crossings or lane dividers."
      }
    ]
  },
  {
    "department": "Sanitation Department",
    "categories": [
      {
        "id": "garbage_dump",
        "label": "Garbage Dump / Overflow",
        "severity_default": 6,
        "icon": "trash-2",
        "description": "Overflowing dustbins or illegal dumping of waste on streets."
      },
      {
        "id": "dead_animal",
        "label": "Dead Animal",
        "severity_default": 6,
        "icon": "skull",
        "description": "Carcasses of stray animals requiring removal."
      },
      {
        "id": "clogged_drain",
        "label": "Clogged Drain / Gutter",
        "severity_default": 8,
        "icon": "waves",
        "description": "Blocked open drains causing water stagnation or overflow."
      }
    ]
  },
  {
    "department": "Electricity Board",
    "categories": [
      {
        "id": "streetlight",
        "label": "Streetlight Not Working",
        "severity_default": 5,
        "icon": "lightbulb-off",
        "description": "Public lights not functioning at night."
      },
      {
        "id": "live_wire",
        "label": "Exposed Live Wire",
        "severity_default": 10,
        "icon": "zap",
        "description": "Loose electrical wires hanging low or exposed junction boxes."
      }
    ]
  },
  {
    "department": "Water Supply Board (Jal Board)",
    "categories": [
      {
        "id": "pipe_leak",
        "label": "Water Pipe Leakage",
        "severity_default": 8,
        "icon": "droplets",
        "description": "Burst pipes wasting clean water or flooding streets."
      },
      {
        "id": "dirty_water",
        "label": "Contaminated Water Supply",
        "severity_default": 9,
        "icon": "flask-conical",
        "description": "Tap water that is muddy, smelly, or unfit for use."
      }
    ]
  },
  {
    "department": "Traffic & Transport",
    "categories": [
      {
        "id": "traffic_signal",
        "label": "Broken Traffic Signal",
        "severity_default": 9,
        "icon": "traffic-cone",
        "description": "Traffic lights not working or stuck on one color."
      },
      {
        "id": "bus_stop",
        "label": "Damaged Bus Stop",
        "severity_default": 3,
        "icon": "bus",
        "description": "Broken shelter, seating, or signage at bus stops."
      }
    ]
  },
  {
    "department": "Horticulture / Parks",
    "categories": [
      {
        "id": "fallen_tree",
        "label": "Fallen Tree / Branch",
        "severity_default": 7,
        "icon": "tree-deciduous",
        "description": "Trees or large branches blocking roads or paths."
      },
      {
        "id": "park_damage",
        "label": "Park Equipment Damage",
        "severity_default": 2,
        "icon": "hammer",
        "description": "Broken benches, swings, or gates in public parks."
      }
    ]
  }
]
This is manner of the data to be used in the prompt and in return give me the id of problem and the severity of the problem
"""
joblib.dump(prompt, "prompt_genai.pkl")
response = model.generate_content([prompt, img])
print(response.text) 