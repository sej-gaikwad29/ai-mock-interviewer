import requests

# Prompt to test
prompt = "Generate one interview question for a frontend developer."

try:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3", "prompt": prompt, "stream": False},
        timeout=60  # seconds
    )

    # Print status and response
    print("Status code:", response.status_code)
    print("Full JSON response:", response.json())

    # Extract the AI-generated text
    question = response.json().get("response", "No response from AI")
    print("\nGenerated Question:\n", question)

except Exception as e:
    print("Error:", e)
    
