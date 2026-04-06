import openai 
import os
from dotenv import load_dotenv

#openai api key
OPENAI_API_KEY = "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"

#load the openai key
load_dotenv()
openai.api_key = OPENAI_API_KEY

#audio file
audio_file = open("Recording.mp3", "rb")

#audio transilate
output = openai.Audio.translate("whisper-1", audio_file)
print(output)