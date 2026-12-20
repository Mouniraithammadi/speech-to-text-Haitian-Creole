import os
from flask import Flask, render_template, request
import whisper
import datetime
from GPT3 import answer

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper
app = Flask(__name__)
i = 0
language = "Haitian Creole"

@app.route('/')
def index():
    return render_template('index.html')
@app.route('/process_audio', methods=['POST' , 'GET'])
def process_audio():
    
    audio_file = request.files['audio']
    
    print(audio_file.filename)
    print(request)
    audio_path = os.path.join('audios', f'{datetime.datetime.now().strftime("%Y%m%d%H%M%S")}'+ audio_file.filename)
    if len(audio_path.split('.')) < 2:
        audio_path = audio_path + '.wav'
    audio_file.save(audio_path)
    text =  whisper.getText(path=audio_path)
    if text == "None":
        return "there is a problem in the server , can you check again after five minutes , thank you !."
    return answer(language , text["text"])
    # return "hi"


if __name__ == '__main__':
    app.run(debug=True)
