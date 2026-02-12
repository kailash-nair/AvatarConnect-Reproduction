"""
Standalone Kokoro TTS Test
Use this if the avater-chatbot-tts API server doesn't work.
Tests Kokoro-82M directly for English synthesis.
"""

from kokoro import KPipeline
import soundfile as sf
import time

# Test English TTS
print("Loading English pipeline...")
pipeline = KPipeline(lang_code='a')  # 'a' = American English

test_sentences = [
    "Hello, how are you today?",
    "I am here to listen and support you.",
    "That sounds incredibly stressful.",
]

for i, text in enumerate(test_sentences):
    start = time.time()
    generator = pipeline(text, voice='af_bella')
    for j, (gs, ps, audio) in enumerate(generator):
        elapsed = (time.time() - start) * 1000  # Convert to ms
        sf.write(f'audio_outputs/english_{i}_{j}.wav', audio, 24000)
        print(f"  Sentence {i}, chunk {j}: {elapsed:.1f} ms")

print("English TTS test complete!")
