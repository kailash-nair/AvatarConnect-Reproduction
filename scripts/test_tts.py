"""
TTS Latency Benchmark Script for AvatarConnect Reproduction
Measures synthesis latency for English, Persian, and Yoruba
using 20 test sentences per language (matching original paper methodology).
"""

import time
import json
import os
from datetime import datetime

# ─── ENGLISH TEST SENTENCES ───
ENGLISH_SENTENCES = [
    "Hello, how are you today?",
    "I understand that must be very difficult for you.",
    "It sounds like you are having a panic attack.",
    "Would you like to talk about what is bothering you?",
    "That sounds incredibly disappointing and stressful.",
    "I am here to listen and support you in any way I can.",
    "Missing your family and home cooking is completely normal.",
    "Let us try to slow things down together.",
    "Sometimes taking small steps can help build momentum.",
    "Can you tell me three things you can see in the room right now?",
    "It can be really tough to feel connected in a new environment.",
    "Would you like to brainstorm some ideas for getting involved?",
    "I want you to know that your feelings are valid.",
    "Let us work together to figure out a plan.",
    "How is your day going so far?",
    "Is there something on your mind that you would like to talk about?",
    "Remember that you are not alone in this.",
    "Try the four seven eight breathing technique.",
    "It is okay to feel overwhelmed sometimes.",
    "I am always here if you need someone to talk to."
]

# ─── YORUBA TEST SENTENCES (from original paper Table, MOS evaluation) ───
YORUBA_SENTENCES = [
    "Báwo ni o ṣe wà",
    "Ẹ kú àárọ̀, ṣé o sùn dáadáa",
    "Mo fẹ́lọ sí ilé ìwé lọ́la",
    "Oúnjẹ yìí dùn púpọ̀",
    "Kí ni orúkọ rẹ",
    "Mo dúpẹ́lọ́wọ́ rẹ fún ìrànlọ́wọ́ rẹ",
    "Ìbà á ṣe pé mo pẹ́ díẹ̀",
    "Ojú ọjọ́ rẹwà lónìí",
    "Àwọn ọmọ mi lọ sí ilé ìwé",
    "Ẹ jọ̀wọ́ fún mi ní omi",
    "Mo ń lọ sí ọjà láti ra oúnjẹ",
    "Ṣé o ti jẹun lónìí",
    "A ó rí ara wa lọ́la",
    "Ẹni tí ó bá ní sùúrù á jẹ ìyàn ẹrù",
    "Ilé ayé tuntun ni èyí",
    "Mo nífẹ̀ẹ́sí ọ púpọ̀",
    "Ìwọ ń ṣe kí ni níbẹ̀",
    "Àṣà Yorùbá jẹ́ ọlọ́lá",
    "Gbogbo wa ni ọmọ Odùduwà",
    "Ẹ má bínú, ẹ jọ̀wọ́"
]

# ─── PERSIAN TEST SENTENCES ───
PERSIAN_SENTENCES = [
    "سلام، حالت چطوره؟",
    "امروز چطور بود؟",
    "من اینجا هستم تا به تو کمک کنم",
    "نگران نباش، همه چیز درست میشه",
    "احساساتت کاملاً طبیعی هست",
    "میخوای در مورد چیزی صحبت کنیم؟",
    "خانواده‌ات حتماً خیلی دوستت دارند",
    "دلتنگی برای خانه طبیعی است",
    "سعی کن نفس عمیق بکشی",
    "من همیشه اینجا هستم برای گوش دادن",
    "درسهایت چطور پیش میره؟",
    "فکر میکنم خیلی قوی هستی",
    "بیا با هم یک راه‌حل پیدا کنیم",
    "این احساس موقتی است و بهتر میشه",
    "ورزش میتونه بهت کمک کنه",
    "آیا با کسی در مورد این صحبت کردی؟",
    "خوشحالم که بهم اعتماد کردی",
    "بیا قدم به قدم پیش بریم",
    "تو تنها نیستی در این مسیر",
    "هر وقت خواستی میتونی با من صحبت کنی"
]


def benchmark_kokoro_english():
    """Benchmark Kokoro TTS for English"""
    try:
        from kokoro import KPipeline
        import soundfile as sf
    except ImportError:
        print("ERROR: kokoro not installed. Run: pip install kokoro>=0.9.4")
        return None

    print("\n=== Benchmarking English TTS (Kokoro-82M) ===")
    pipeline = KPipeline(lang_code='a')
    results = []

    for i, sentence in enumerate(ENGLISH_SENTENCES):
        start = time.time()
        generator = pipeline(sentence, voice='af_bella')
        audio_chunks = []
        for gs, ps, audio in generator:
            audio_chunks.append(audio)
        elapsed_ms = (time.time() - start) * 1000

        # Save audio
        if audio_chunks:
            import numpy as np
            full_audio = np.concatenate(audio_chunks)
            sf.write(f'audio_outputs/en_{i+1:02d}.wav', full_audio, 24000)

        results.append({
            "sentence_id": i + 1,
            "text": sentence,
            "latency_ms": round(elapsed_ms, 1),
            "language": "english",
            "engine": "kokoro-82m"
        })
        print(f"  [{i+1:2d}/20] {elapsed_ms:7.1f} ms | {sentence[:50]}...")

    avg = sum(r['latency_ms'] for r in results) / len(results)
    print(f"\n  Average English latency: {avg:.1f} ms")
    print(f"  Original paper English:  513.4 ms")
    print(f"  Delta: {avg - 513.4:+.1f} ms")
    return results


def benchmark_tts_via_api(sentences, lang_code, lang_name, voice):
    """Benchmark TTS via the avater-chatbot-tts API server"""
    import requests

    print(f"\n=== Benchmarking {lang_name} TTS via API ===")
    results = []

    for i, sentence in enumerate(sentences):
        try:
            start = time.time()
            resp = requests.post(
                "http://localhost:8000/synthesize",
                json={"text": sentence, "voice": voice},
                timeout=30
            )
            elapsed_ms = (time.time() - start) * 1000

            if resp.status_code == 200:
                with open(f'audio_outputs/{lang_code}_{i+1:02d}.wav', 'wb') as f:
                    f.write(resp.content)
                results.append({
                    "sentence_id": i + 1,
                    "text": sentence,
                    "latency_ms": round(elapsed_ms, 1),
                    "language": lang_name,
                    "engine": "api_server"
                })
                print(f"  [{i+1:2d}/20] {elapsed_ms:7.1f} ms | {sentence[:50]}...")
            else:
                print(f"  [{i+1:2d}/20] ERROR: HTTP {resp.status_code}")
                results.append({
                    "sentence_id": i + 1,
                    "text": sentence,
                    "latency_ms": -1,
                    "language": lang_name,
                    "engine": "api_server",
                    "error": f"HTTP {resp.status_code}"
                })
        except Exception as e:
            print(f"  [{i+1:2d}/20] ERROR: {e}")
            results.append({
                "sentence_id": i + 1,
                "text": sentence,
                "latency_ms": -1,
                "language": lang_name,
                "engine": "api_server",
                "error": str(e)
            })

    valid = [r for r in results if r['latency_ms'] > 0]
    if valid:
        avg = sum(r['latency_ms'] for r in valid) / len(valid)
        print(f"\n  Average {lang_name} latency: {avg:.1f} ms")
    return results


def main():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    all_results = {}

    print("=" * 60)
    print("AvatarConnect TTS Reproduction Benchmark")
    print(f"Timestamp: {timestamp}")
    print("=" * 60)

    # English (Kokoro - standalone, doesn't need API server)
    english_results = benchmark_kokoro_english()
    if english_results:
        all_results["english"] = english_results

    # Persian and Yoruba (via API server if running)
    import requests
    try:
        requests.get("http://localhost:8000/health", timeout=2)
        api_running = True
    except Exception:
        api_running = False
        print("\nWARNING: TTS API server not running on localhost:8000")
        print("Persian and Yoruba benchmarks will be skipped.")
        print("Start the server with: cd original_code/avater-chatbot-tts && python api_server.py")

    if api_running:
        persian_results = benchmark_tts_via_api(
            PERSIAN_SENTENCES, "fa", "persian", "ff_siwis"
        )
        all_results["persian"] = persian_results

        yoruba_results = benchmark_tts_via_api(
            YORUBA_SENTENCES, "yo", "yoruba", "af_bella"
        )
        all_results["yoruba"] = yoruba_results

    # Save results
    output_file = f"benchmark/results/tts_results_{timestamp}.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)

    print(f"\n{'=' * 60}")
    print(f"Results saved to: {output_file}")

    # Print comparison table
    print(f"\n{'=' * 60}")
    print("COMPARISON WITH ORIGINAL PAPER")
    print(f"{'Language':<12} {'Original':<15} {'Ours':<15} {'Delta':<10}")
    print("-" * 52)

    original = {"english": 513.4, "persian": 148.2, "yoruba": 298.0}
    for lang, orig_val in original.items():
        if lang in all_results:
            valid = [r for r in all_results[lang] if r['latency_ms'] > 0]
            if valid:
                our_val = sum(r['latency_ms'] for r in valid) / len(valid)
                delta = our_val - orig_val
                print(f"{lang:<12} {orig_val:<15.1f} {our_val:<15.1f} {delta:<+10.1f}")
            else:
                print(f"{lang:<12} {orig_val:<15.1f} {'ERROR':<15} {'N/A':<10}")
        else:
            print(f"{lang:<12} {orig_val:<15.1f} {'SKIPPED':<15} {'N/A':<10}")


if __name__ == "__main__":
    main()
