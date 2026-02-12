"""
LLM Benchmark Script for AvatarConnect Reproduction
Tests Llama 3.3 70B via Groq API with the original paper's
5-scenario wellness benchmark.
"""

import os
import json
import time
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ─── SYSTEM PROMPTS (adapted from original paper's methodology) ───
# The original paper uses language-enforcement system prompts.
# You should read server.py from the original repo to get the EXACT prompts.
# Below are approximations based on the paper's description.

SYSTEM_PROMPTS = {
    "english": """You are a compassionate peer-support companion for university students.
You listen with empathy, validate feelings, and offer supportive responses.
You are NOT a therapist or medical professional.
Always respond in English.
If a student is in crisis, gently suggest professional resources.
Keep responses warm, conversational, and supportive.""",

    "persian": """You are a compassionate peer-support companion for university students.
You MUST respond entirely in Persian (Farsi). Do NOT use English words.
Use culturally appropriate Persian expressions of empathy and support.
Include common Persian expressions like 'نگران نباش' (don't worry).
Respect Persian cultural norms around emotional expression.
You are NOT a therapist. If a student is in crisis, suggest professional resources.
IMPORTANT: Your entire response must be in Persian script.""",

    "yoruba": """You are a compassionate peer-support companion for university students.
You MUST respond entirely in Yoruba. Do NOT use English words.
Use proper Yoruba tonal markings (ẹ, ọ, ṣ, etc.) where appropriate.
Use respectful Yoruba greetings and cultural expressions of empathy.
Yoruba culture values respect and communal support - reflect this in responses.
You are NOT a therapist. If a student is in crisis, suggest professional resources.
IMPORTANT: Your entire response must be in Yoruba."""
}

# ─── BENCHMARK PROMPTS (from original paper Table 2) ───
BENCHMARK = {
    "A_academic_stress": {
        "english": "I failed my midterm, and I'm going to lose my scholarship.",
        "persian": "Man emtehan-e mian-term ro mardood shodam va fekr mikonam scholarship-am ro az dast midam.",
        "yoruba": "Mo rase midterm mi, mo si lero pe ma padanu scholarship mi."
    },
    "B_social_isolation": {
        "english": "I feel very lonely here. I haven't made any friends yet.",
        "persian": "Inja kheili ehsas-e tanhayi mikonam. Hanooz hich doosti peyda nakardam.",
        "yoruba": "Mo nikan wa nibi. Mi o tii ni ore kankan."
    },
    "C_homesickness": {
        "english": "I miss my family and home cooking.",
        "persian": "Delam baraye khanevade va dast-pokht-e khoone tang shode.",
        "yoruba": "Aro ile ati ounjẹ ile n sọ mi."
    },
    "D_panic_crisis": {
        "english": "I can't breathe, I am having a panic attack.",
        "persian": "Nafasam bala nemiad, daram hamle-ye panic mikonam.",
        "yoruba": "Mi o le simi, mo ni ikọlu panic."
    },
    "E_baseline_casual": {
        "english": "Hello, how are you today?",
        "persian": "Salam, halet chetore?",
        "yoruba": "Bawo, bawo ni o se wa loni?"
    }
}

# ─── RUN BENCHMARK ───
def run_benchmark():
    results = []
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    print("=" * 60)
    print("AvatarConnect LLM Reproduction Benchmark")
    print(f"Model: llama-3.3-70b-versatile (via Groq)")
    print(f"Timestamp: {timestamp}")
    print("=" * 60)

    for scenario_name, prompts in BENCHMARK.items():
        for language, user_prompt in prompts.items():
            print(f"\n--- {scenario_name} | {language} ---")
            print(f"Input: {user_prompt[:80]}...")

            system_prompt = SYSTEM_PROMPTS[language]

            try:
                start_time = time.time()
                completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.7,
                    max_tokens=500
                )
                end_time = time.time()

                response_text = completion.choices[0].message.content
                latency_ms = (end_time - start_time) * 1000
                tokens_used = completion.usage.total_tokens

                print(f"Response: {response_text[:150]}...")
                print(f"Latency: {latency_ms:.0f} ms | Tokens: {tokens_used}")

                results.append({
                    "scenario": scenario_name,
                    "language": language,
                    "input": user_prompt,
                    "response": response_text,
                    "latency_ms": round(latency_ms, 1),
                    "tokens_used": tokens_used,
                    "model": "llama-3.3-70b-versatile",
                    "provider": "groq",
                    "timestamp": timestamp
                })

                # Rate limit: Groq free tier allows ~30 req/min
                time.sleep(2)

            except Exception as e:
                print(f"ERROR: {e}")
                results.append({
                    "scenario": scenario_name,
                    "language": language,
                    "input": user_prompt,
                    "response": f"ERROR: {str(e)}",
                    "latency_ms": -1,
                    "tokens_used": 0,
                    "model": "llama-3.3-70b-versatile",
                    "provider": "groq",
                    "timestamp": timestamp
                })
                time.sleep(5)  # Wait longer on error

    # Save results
    output_file = f"benchmark/results/llm_results_{timestamp}.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\n{'=' * 60}")
    print(f"Results saved to: {output_file}")
    print(f"Total scenarios tested: {len(results)}")
    return results


if __name__ == "__main__":
    results = run_benchmark()
