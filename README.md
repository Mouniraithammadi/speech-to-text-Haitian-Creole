# Haitian Creole Voice Assistant

The app accepts an audio upload, transcribes it with the `DRAGOO/whisper_Fr_Ht` model and passes the transcript to a response generator configured for Haitian Creole.

## Try a local request

With the Flask app running locally, send a short recording you own.

```bash
curl -F 'audio=@sample.wav' http://127.0.0.1:5000/process_audio
```

The endpoint returns the generated reply. To evaluate transcription separately, inspect the text returned by `whisper.py`.

## Privacy

The prototype writes uploads to the `audios` directory. Use consented test audio and remove local copies after testing. Review external processing before sharing recordings.

## Follow one request

| Stage | Source | Check |
| --- | --- | --- |
| Audio upload | [app.py](app.py) | The request contains a file named `audio`. |
| Transcription | [whisper.py](whisper.py) | Compare the recognized words with a known recording. |
| Reply | [GPT3.py](GPT3.py) | Check that the response addresses the transcript in Haitian Creole. |

For a failed request, check the upload directory and model availability before debugging reply generation. Keep service credentials in private local settings.

---

**Topics** · [python](https://github.com/topics/python) · [flask](https://github.com/topics/flask) · [whisper](https://github.com/topics/whisper) · [speech-to-text](https://github.com/topics/speech-to-text) · [haitian-creole](https://github.com/topics/haitian-creole)
