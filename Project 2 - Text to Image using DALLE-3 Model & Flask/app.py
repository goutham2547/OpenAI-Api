import openai 
import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template

#openai api key
OPENAI_API_KEY = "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"

#load the openai key
load_dotenv()
openai.api_key = OPENAI_API_KEY

app = Flask(__name__)

@app.route('/')
def index():
  return render_template('index.html', )
  

@app.route('/generateimages/<prompt>')
def generate(prompt):
  print("prompt:", prompt)
  response = openai.Image.create(prompt=prompt, n=5, size="256x256") 
  print(response)
  return jsonify(response)

if __name__ == "__main__":
    app.run(debug=True,use_reloader=False)