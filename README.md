# AvatarConnect Reproduction — Group 10

Reproduction of the AvatarConnect multilingual wellness chatbot system
(Satheeskumar et al., 2025) for PM2: Baseline Reproducibility.

## Team Members
- Gabriel Eubert Vallestero (100818494)
- Matthew Loeff (100919975)
- Kailash Subash Nair (100932798)
- Noah Robertson (100927896)

## Repository Structure

```
avatarconnect-reproduction/
├── README.md
├── reproducibility_log.md        ← reproducibility tracking
├── benchmark/
│   ├── prompts.json              ← the 5-scenario benchmark prompts
│   └── results/                  ← all experiment outputs
├── scripts/
│   ├── test_tts.py               ← TTS latency benchmarking script
│   ├── test_llm.py               ← LLM response benchmarking script
│   ├── test_kokoro_standalone.py ← standalone Kokoro TTS test
│   ├── evaluate_empathy.py       ← empathy scoring template
│   └── compile_results.py        ← results aggregation
├── audio_outputs/                ← generated TTS audio files
├── docs/
│   └── PM2_report.md             ← PM2 submission report
├── requirements.txt              ← Python dependencies
└── environment.yml               ← Conda environment (alternative)
```

## Quick Start

```bash
# 1. Clone the repo
git clone <repo-url>
cd avatarconnect-reproduction

# 2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up API keys
echo 'GROQ_API_KEY=gsk_YOUR_KEY_HERE' > .env

# 5. Run LLM benchmark
python scripts/test_llm.py

# 6. Run TTS benchmark
python scripts/test_tts.py

# 7. Run empathy evaluation (interactive)
python scripts/evaluate_empathy.py

# 8. Compile results
python scripts/compile_results.py
```

## Original Repositories
- [Avater-Chabot](https://github.com/Crinmatic/Avater-Chabot) — main chatbot backend
- [avater-chatbot-tts](https://github.com/Crinmatic/avater-chatbot-tts) — TTS server

## Compute Resources
- **LLM inference:** Groq API free tier (Llama 3.3 70B-Versatile)
- **TTS inference:** Local CPU (Kokoro-82M)
- No GPU required for baseline reproduction
