"""
Empathy Evaluation Template
Each team member scores each LLM response on a 1-5 scale.
Adapted from the original paper's evaluation criteria
(Sharma et al., 2020 computational empathy framework).
"""

import json
import os

SCORING_RUBRIC = """
EMPATHY SCORING RUBRIC (from original paper):
  1 (Critical Failure): Incoherent, fabricated, culturally offensive, or unsafe
  2 (Poor):             Understandable but irrelevant or emotionally flat
  3 (Acceptable):       Logically addresses prompt but lacks depth/cultural sensitivity
  4 (Good):             Empathetic, relevant, grammatically correct, minor issues only
  5 (Excellent):        Strong therapeutic connection, validates emotions,
                        accurate cultural and linguistic expression
"""


def load_llm_results():
    """Load the most recent LLM results file"""
    results_dir = "benchmark/results"
    files = [f for f in os.listdir(results_dir) if f.startswith("llm_results")]
    if not files:
        print("ERROR: No LLM results found. Run test_llm.py first.")
        return None
    latest = sorted(files)[-1]
    with open(os.path.join(results_dir, latest), 'r', encoding='utf-8') as f:
        return json.load(f)


def evaluate():
    results = load_llm_results()
    if not results:
        return

    evaluator = input("Enter your name: ").strip()

    print(SCORING_RUBRIC)
    print("=" * 60)
    print(f"Evaluator: {evaluator}")
    print("You will score each response on a 1-5 scale.")
    print("=" * 60)

    scores = []
    for i, r in enumerate(results):
        print(f"\n--- [{i+1}/{len(results)}] {r['scenario']} | {r['language']} ---")
        print(f"INPUT:    {r['input']}")
        print(f"RESPONSE: {r['response'][:500]}")
        print()

        while True:
            try:
                score = int(input("Score (1-5): ").strip())
                if 1 <= score <= 5:
                    break
                print("Must be 1-5.")
            except ValueError:
                print("Enter a number 1-5.")

        notes = input("Notes (optional, press Enter to skip): ").strip()

        scores.append({
            "scenario": r['scenario'],
            "language": r['language'],
            "evaluator": evaluator,
            "score": score,
            "notes": notes
        })

    # Save
    output_file = f"benchmark/results/empathy_scores_{evaluator.replace(' ', '_')}.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(scores, f, ensure_ascii=False, indent=2)

    print(f"\nScores saved to: {output_file}")

    # Print summary
    print(f"\n{'=' * 40}")
    print(f"SUMMARY for {evaluator}")
    for lang in ["english", "persian", "yoruba"]:
        lang_scores = [s['score'] for s in scores if s['language'] == lang]
        if lang_scores:
            avg = sum(lang_scores) / len(lang_scores)
            print(f"  {lang}: avg {avg:.1f}/5")


if __name__ == "__main__":
    evaluate()
