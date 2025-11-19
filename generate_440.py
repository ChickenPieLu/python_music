import numpy as np
import wave

duration = 5
frequency = 440
sample_rate = 44100
amplitude = 16000

t = np.linspace(0, duration, int(duration*sample_rate), endpoint=False)

audio = amplitude * np.sin(2 * np.pi * frequency * t)

audio = audio.astype(np.int16)

with wave.open("440Hz.wav","wb") as wf:
    wf.setnchannels(1) #single channel
    wf.setsampwidth(2) #two bytes = int16 
    wf.setframerate(sample_rate)
    wf.writeframes(audio.tobytes())