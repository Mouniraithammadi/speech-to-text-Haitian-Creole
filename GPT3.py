import openai
import yaml


with open('config.yaml') as f:
    config = yaml.load(f, Loader=yaml.FullLoader)
api_key = config['OPENAI_KEY']
openai.api_key = api_key


def answer(lng , text):
    prompt = f"we extract text from audio in {lng} , this is the text '{text}' , can you return it to me corected in {lng}" \
             f"text corect in {lng} : "
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=1000
    )
    corected_text = response.choices[0].text.strip()

    return corected_text





