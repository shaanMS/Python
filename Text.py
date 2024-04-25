import whisper

model = whisper.load_model("base")

transcription = model.transcribe("V.mp3")

print(transcription["text"])



