# To run this Flask app:
# 1. Open a terminal in this folder.
# 2. Make sure you have installed all dependencies:
#    pip install flask openai GitPython
# 3. Start the server:
#    python app.py
# 4. Visit http://127.0.0.1:5000 in your browser.

from flask import Flask, request, jsonify, render_template
from repo_handler import process_repository
import requests
import google.generativeai as genai


app = Flask(__name__, static_url_path='/static')

# Hugging Face Inference API token (optional for higher rate limits)
HF_API_TOKEN = ""  # Set your token here if you have one


@app.route('/')
def index():
    return render_template('index.html')


# New route for form submission
@app.route('/process_repo', methods=['POST'])
def process_repo():
    role = request.form.get('role')
    repo_url = request.form.get('repo_link')

    if not repo_url or not role:
        return render_template('index.html', error='Missing repo link or role.')

    try:
        merged_text = process_repository(repo_url)
        # Gemini API for summarization
        genai.configure(api_key="AIzaSyD_s-QLtxSDLwPs9FCkiDkOxX1h9uxQBWQ")
        model = genai.GenerativeModel('gemini-2.0-flash')
        prompt = f"Summarize the following codebase:\n\n{merged_text[:2000]}"
        response = model.generate_content(prompt)
        summary = response.text.strip() if hasattr(response, 'text') else str(response)
        return render_template('index.html', result=summary)
    except Exception as e:
        return render_template('index.html', error=str(e))
    except Exception as e:
        return render_template('index.html', error=str(e))

if __name__ == '__main__':
    app.run(debug=True)
