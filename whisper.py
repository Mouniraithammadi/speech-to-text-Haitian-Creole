from transformers import pipeline
transcript = pipeline("automatic-speech-recognition", model="YassineKader/whisper_HT")
def getText(path):
    try:
        return transcript("audios/path")

    except:
        return "there is a problem , try again "
