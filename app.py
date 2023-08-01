import os
from flask import Flask, render_template, request
app = Flask(__name__)
i = 0
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/process_audio', methods=['POST'])
def process_audio():
    # Get the uploaded audio file
    audio_file = request.files['audio']

    # Save the audio file to the 'audios' folder
    global i
    audio_path = os.path.join('audios', f'recording{i}.wav')
    i = i+1
    audio_file.save(audio_path)

    # Here, you can process the audio and generate a reply using your chatbot logic
    # For simplicity, let's return a static reply
    return "Hi! I'm your chatbot. You said something."

if __name__ == '__main__':
    app.run(debug=True)
