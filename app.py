from flask import Flask, request, jsonify, render_template
import requests
import logging

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__, template_folder="templates")

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"

# Serve the HTML UI
@app.route("/")
def home():
    return render_template("index.html")  # Flask looks inside "templates/" folder

# Get interview question
# @app.route("/get-question", methods=["POST"])
# def get_question():
#     data = request.json
#     role = data.get("role", "Software Developer")
#     prompt = f"Generate one interview question for a {role}."

#     try:
#         response = requests.post(
#             OLLAMA_URL,
#             json={"model": MODEL_NAME, "prompt": prompt, "stream": False},
#             timeout=60
#         )
#         question = response.json().get("response", "No response from AI")
#         return jsonify({"question": question})
#     except Exception as e:
#         logger.error(f"Error generating question: {e}")
#         return jsonify({"question": f"Error fetching question: {e}"}), 500
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"
import httpx

@app.route("/get-question", methods=["POST"])
async def get_question():
    data = request.json
    role = data.get("role", "Software Developer")
    prompt = f"Generate one interview question for a {role}."

    async with httpx.AsyncClient(timeout=30) as client:
        r = await client.post(OLLAMA_URL, json={"model": MODEL_NAME, "prompt": prompt, "stream": False,"max_tokens": 100},timeout=120)
        question = r.json().get("response", "No response from AI")
    return jsonify({"question": question})

# Evaluate answer
@app.route("/evaluate", methods=["POST"])
def evaluate():
    data = request.json
    answer = data.get("answer", "")
    prompt = f"""
Evaluate this interview answer:
"{answer}"

Give:
1. Score out of 10
2. Feedback
3. Improvement suggestion
"""
    try:
        response = requests.post(
            OLLAMA_URL,
            json={"model": MODEL_NAME, "prompt": prompt, "stream": False,"max_tokens": 150},
            timeout=120
        )
        feedback = response.json().get("response", "No response from AI")
        return jsonify({"feedback": feedback})
    except Exception as e:
        logger.error(f"Error evaluating answer: {e}")
        return jsonify({"feedback": f"Error fetching feedback: {e}"}), 500

if __name__ == "__main__":
    app.run(debug=True)