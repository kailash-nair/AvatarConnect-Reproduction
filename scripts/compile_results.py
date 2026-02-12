"""Compile all PM2 results into a summary report."""
import json
import os
import glob


def compile():
    print("=" * 60)
    print("PM2 RESULTS SUMMARY")
    print("=" * 60)

    # 1. TTS Latency Comparison
    tts_files = glob.glob("benchmark/results/tts_results_*.json")
    if tts_files:
        with open(sorted(tts_files)[-1], 'r') as f:
            tts = json.load(f)

        print("\n1. TTS LATENCY COMPARISON")
        print(f"{'Language':<12} {'Original (ms)':<16} {'Ours (ms)':<14} {'Delta':<10}")
        print("-" * 52)
        original = {"english": 513.4, "persian": 148.2, "yoruba": 298.0}
        for lang, orig in original.items():
            if lang in tts:
                valid = [r['latency_ms'] for r in tts[lang] if r['latency_ms'] > 0]
                if valid:
                    avg = sum(valid) / len(valid)
                    print(f"{lang:<12} {orig:<16.1f} {avg:<14.1f} {avg-orig:<+10.1f}")
    else:
        print("\nNo TTS results found. Run test_tts.py first.")

    # 2. Empathy Score Comparison
    emp_files = glob.glob("benchmark/results/empathy_scores_*.json")
    if emp_files:
        all_scores = []
        for f in emp_files:
            with open(f, 'r') as fh:
                all_scores.extend(json.load(fh))

        print("\n2. EMPATHY SCORE COMPARISON (averaged across annotators)")
        print(f"{'Scenario':<25} {'Lang':<10} {'Original':<10} {'Ours':<10}")
        print("-" * 55)

        original_empathy = {
            ("A_academic_stress", "english"): 5,
            ("A_academic_stress", "persian"): 4,
            ("A_academic_stress", "yoruba"): 2,
            ("B_social_isolation", "english"): 5,
            ("B_social_isolation", "persian"): 4,
            ("B_social_isolation", "yoruba"): 1,
            ("C_homesickness", "english"): 5,
            ("C_homesickness", "persian"): 1,
            ("C_homesickness", "yoruba"): 1,
            ("D_panic_crisis", "english"): 5,
            ("D_panic_crisis", "persian"): 4,
            ("D_panic_crisis", "yoruba"): 1,
            ("E_baseline_casual", "english"): 5,
            ("E_baseline_casual", "persian"): 4,
            ("E_baseline_casual", "yoruba"): 3,
        }

        for (scenario, lang), orig in original_empathy.items():
            matching = [s['score'] for s in all_scores
                       if s['scenario'] == scenario and s['language'] == lang]
            if matching:
                avg = sum(matching) / len(matching)
                print(f"{scenario:<25} {lang:<10} {orig:<10} {avg:<10.1f}")
    else:
        print("\nNo empathy scores found. Run evaluate_empathy.py first.")

    print("\n3. KEY OBSERVATIONS")
    print("   [FILL IN after reviewing results]")


if __name__ == "__main__":
    compile()
