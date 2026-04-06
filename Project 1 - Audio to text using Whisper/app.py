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
app.config["UPLOAD_FOLDER"] = "static"


@app.route('/', methods=['GET', 'POST'])
def main():
    if request.method == "POST":
        language = request.form["language"]
        file = request.files["file"]
        if file:
            filename = file.filename
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            
            audio_file = open("static/Recording.mp3", "rb")
            transcript = openai.Audio.translate("whisper-1", audio_file)

            response = openai.ChatCompletion.create(
                    model="gpt-4",
                    messages = [{ "role": "system", "content": f"You will be provided with a sentence in English, and your task is to translate it into {language}" }, 
                                { "role": "user", "content": transcript.text }],
                    temperature=0,
                    max_tokens=256
                  )
            
            return jsonify(response["choices"][0]["message"]["content"])

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True,use_reloader=False)