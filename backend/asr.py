import whisper

model = whisper.load_model("base")

def speech_to_text(audio_chunk):
    # convert audio chunk properly in production
    result = model.transcribe(audio_chunk)
    return result["text"]
