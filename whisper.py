from transformers import pipeline
transcript = pipeline("automatic-speech-recognition", model="DRAGOO/whisper_Fr_Ht")
# def getText(path):
#     print(path)
#     try:
#         return transcript(path)

#     except:
#         return "None"
def getText(path):
    return transcript(path)

    