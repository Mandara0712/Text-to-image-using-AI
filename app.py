from flask import Flask, render_template, request, jsonify
import requests
import base64
from urllib.parse import quote

app = Flask(__name__)

print("Using Pollinations.ai (Free API - No key required)")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate-image", methods=["POST"])
def generate_image():
    data = request.get_json()
    prompt = data.get("prompt", "")
    width = data.get("width", 1024)
    height = data.get("height", 1024)
    
    if not prompt:
        return jsonify({"error": "Prompt is required"}), 400

    try:
        # Pollinations.ai API - completely free, no API key needed
        # URL format: https://image.pollinations.ai/prompt/{prompt}?width={width}&height={height}
        encoded_prompt = quote(prompt)
        image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width={width}&height={height}&nologo=true&model=flux"
        
        # Retry logic for better reliability
        max_retries = 3
        for attempt in range(max_retries):
            try:
                # Fetch the image with longer timeout
                response = requests.get(image_url, timeout=90)
                
                if response.status_code == 200:
                    # Convert to base64 for consistent handling with history
                    image_base64 = base64.b64encode(response.content).decode('utf-8')
                    image_data_url = f"data:image/jpeg;base64,{image_base64}"
                    return jsonify({"image_url": image_data_url})
                
                elif response.status_code == 502 and attempt < max_retries - 1:
                    # Server error, retry
                    print(f"Attempt {attempt + 1} failed with 502, retrying...")
                    continue
                else:
                    return jsonify({"error": f"Failed to generate image. The AI service is temporarily unavailable. Please try again in a moment."}), response.status_code
                    
            except requests.exceptions.Timeout:
                if attempt < max_retries - 1:
                    print(f"Attempt {attempt + 1} timed out, retrying...")
                    continue
                else:
                    return jsonify({"error": "Image generation timed out after multiple attempts. Please try again."}), 504
        
        return jsonify({"error": "Failed after multiple attempts. Please try again later."}), 500

    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500

if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(debug=True)
