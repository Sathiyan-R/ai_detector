from fastapi import FastAPI, WebSocket
from asr import speech_to_text
from model import detect_fraud

app = FastAPI()

@app.websocket("/ws/audio")
async def audio_stream(websocket: WebSocket):
    await websocket.accept()
    while True:
        audio_chunk = await websocket.receive_bytes()
        text = speech_to_text(audio_chunk)
        result = detect_fraud(text)
        await websocket.send_json(result)
