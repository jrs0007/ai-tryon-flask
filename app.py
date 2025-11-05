from flask import Flask, request, jsonify
import requests, base64, os

app = Flask(__name__)

HF_TOKEN = os.getenv("HF_TOKEN")
SPACE_URL = os.getenv("SPACE_URL")

def to_data_url(file):
    return "data:image/png;base64," + base64.b64encode(file.read()).decode()

@app.route("/")
def home():
    return "<h2>Virtual Try-On API is running ✅</h2>"

@app.route("/generate", methods=["POST"])
def generate():
    model = request.files["model"]
    garment = request.files["garment"]
    prompt = request.form.get("prompt", "studio background, realistic")

    payload = {"data": [to_data_url(model), to_data_url(garment), prompt]}
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}

    res = requests.post(f"{SPACE_URL}/api/predict", headers=headers, json=payload)
    return jsonify(res.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
