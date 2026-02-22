from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder='../frontend')
CORS(app)

ASI_API_KEY = os.getenv("ASI_ONE_API_KEY")

# ─── Serve Frontend ───────────────────────────────────
@app.route('/')
def index():
    return send_from_directory('../frontend', 'index.html')

# ─── Explain Route ────────────────────────────────────
@app.route('/explain', methods=['POST'])
def explain():
    data = request.json
    medicine = data.get('medicine', '')
    if not medicine:
        return jsonify({'error': 'No medicine name provided'}), 400

    response = requests.post(
        'https://api.asi1.ai/v1/chat/completions',
        headers={
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {ASI_API_KEY}'
        },
        json={
            'model': 'asi1-mini',
            'messages': [{
                'role': 'user',
                'content': f'''You are a medical assistant. I scanned a medicine label and got this raw OCR text:

"{medicine}"

From this text, identify the actual medicine name and explain it in simple plain language.

Return ONLY a JSON object in this exact format:
{{
  "name": "The actual medicine name you identified",
  "uses": "What it is used for in 2-3 sentences",
  "sideEffects": "Common side effects in 2-3 sentences",
  "dosage": "Typical dosage info in 1-2 sentences",
  "avoid": "What food or drugs to avoid in 1-2 sentences",
  "doctor": "When to see a doctor in 1-2 sentences"
}}'''
            }],
            'temperature': 0.4,
            'max_tokens': 600
        }
    )

    import re, json
    content = response.json()['choices'][0]['message']['content']
    match = re.search(r'\{[\s\S]*\}', content)
    info = json.loads(match.group())
    return jsonify(info)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)