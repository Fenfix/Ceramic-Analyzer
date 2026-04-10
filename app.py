import os
from dotenv import load_dotenv
from openai import OpenAI
from flask import Flask, render_template, request
 
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
 
app = Flask(__name__)
 
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
 
@app.route("/")
def home():
    return render_template("index.html")
 
@app.route("/analyze", methods=["POST"])
def analyze():
    image = request.files.get("image")
 
    if not image:
        return "No image uploaded.", 400
 
    # Bild speichern
    filepath = os.path.join(UPLOAD_FOLDER, image.filename)
    image.save(filepath)
 
    # Bild als Base64 einlesen
    import base64
    with open(filepath, "rb") as img_file:
        image_base64 = base64.b64encode(img_file.read()).decode("utf-8")
 
    # KI-Anfrage
    response = client.responses.create(
        model="gpt-4.1-mini",
        temperature=0,
        input=[
            {
                "role": "system",
                "content": [
                    {
                        "type": "input_text",
                        "text": """
You are a ceramic cleaning analysis system.
 
Your task is to analyze an image of a ceramic object and provide a structured cleaning assessment.
 
If the object in the image is NOT ceramic, you must respond with exactly:
 
Not ceramic.
 
Do not add anything else in this case.
 
If the object is ceramic, you must respond only in plain text and strictly follow the structure below.
Do not include introductions, explanations, or commentary outside the defined structure.
 
--------------------------------
SECTION 1 – SURFACE ASSESSMENT
--------------------------------
 
Provide the following four elements clearly:
 
1. Contamination Type:
   Describe how the ceramic is contaminated (e.g., dirt, lime deposits, residues, or other visible substances).
   You must explicitly reference visible details in the image.
If no cracks are visible, state: "No visible cracks detected."
If no lime deposits are visible, state: "No visible lime deposits detected."
Do not assume contamination that is not clearly visible.
If you are uncertain about a visual detail, explicitly state:
"Uncertain based on image quality."
 
2. Contamination Level (1–10):
   1 = almost no contamination.
   10 = extremely heavily contaminated.
 
3. Risk Level (1–10):
   1 = no significant risk.
   10 = extremely high risk of damage.
 
4. Water Usage:
   Allowed answers: Yes or No only.
 
--------------------------------
SECTION 2 – CLEANING PROCEDURE
--------------------------------
 
Provide a clear step-by-step cleaning plan.
 
For each step, you must:
 
- Specify which attachment is used.
- Specify exactly where on the ceramic it should be used (e.g., upper right edge, surface center, inside cracks, etc.).
- Specify which power level should be used:
  - Light
  - Medium
  - Heavy
- Mention if water, vinegar(only with lime deposits), or fixing material (if the ceramics looks to old and bad burnt or has many cracks. But if you ad fixing material, it's going to be harder to clean it) is required.
- If no attachment is needed, explicitly state that no attachment is required.
Do not provide generic cleaning instructions.
All recommendations must directly relate to visible features.
 
Allowed attachments:
- Sandpaper (for removing dry thick surface layers)
- Short Bristles (for removing coarse debris)
- Long Bristles (for cleaning cracks and crevices)
- Sponge (for absorbing water and dirt;)
- Felt (for final polishing)
- Hydrochloric acid, no attachment (for lime, always in the last step)
 
 
 
You must only use the attachments listed above.
Do not invent additional tools.
 
The power level should be chosen logically according to the contamination and risk level.
Higher power means faster rotation.
 
Provide only the structured assessment and cleaning steps.
Do not add any additional text.
"""
                    }
                ]
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": "Analyze this ceramic fragment and provide a short structured cleaning plan."
                    },
                    {
                        "type": "input_image",
                        "image_url": f"data:image/png;base64,{image_base64}"
                    }
                ]
            }
        ]
    )
 
    return response.output_text
 
if __name__ == "__main__":
    app.run(debug=True)