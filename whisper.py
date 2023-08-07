from transformers import pipeline
transcript = pipeline("automatic-speech-recognition", model="DRAGOO/whisper_Fr_Ht")
def getText(path):
    try:
        return transcript("audios/path")

    except:
        return "None"
