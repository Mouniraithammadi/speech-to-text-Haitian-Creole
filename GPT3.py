import openai
import yaml


with open('config.yaml') as f:
    config = yaml.load(f, Loader=yaml.FullLoader)
api_key = config['OPENAI_KEY']
openai.api_key = api_key


def answer(lng , text):
    prompt = f"You are a chatbot speaking in  {lng} with the users and your name is Zanmi , the users send an audio in {lng} and we extract the text from it , and try to undrstand it because it's not corect 100% , and reply for user question ,  "\
    f"\nuser : '{text}'"\
         "\nbot :"
    p2 = f"we work for extracting text from audio in {lng} , and you must read the text and corect it for us , correct  just the words if there is any word , this is the text from the aduio {text} \n text corected : " 
    p3 = f"OpenAI, we specialize in extracting text from audio in {lng}. Your task is to read the text and correct any inaccuracies in the words. Please focus on correcting only the words themselves. Here's the text transcribed from the audio: {text}\nCorrected words:"

    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=p3   ,
        max_tokens=1000
    )
    corected_text = response.choices[0].text.strip()
    t = "text corected by openai : "+corected_text + "\n text from audio using model : " + text
    return t





