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
