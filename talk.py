import sounddevice as sd
import numpy as np
import io
import wave
from piper.voice import PiperVoice

# Load Piper voice
voice = PiperVoice.load("en_US-libritts-high.onnx")

print("💬 Type something and press [ENTER]. Piper will speak it. (CTRL+C to quit)")

while True:
    try:
        text = input("> ")
        if not text.strip():
            continue

        # In-memory WAV file
        buffer = io.BytesIO()
        with wave.open(buffer, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)  # 16-bit audio
            wf.setframerate(22050)  # default Piper rate, may vary
            voice.synthesize_wav(text, wf)

        # Rewind buffer and read back
        buffer.seek(0)
        with wave.open(buffer, "rb") as wf:
            audio = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
            samplerate = wf.getframerate()

        # Play
        sd.play(audio, samplerate=samplerate)
        sd.wait()

    except KeyboardInterrupt:
        print("\n👋 Exiting.")
        break
