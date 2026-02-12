# Project Milestone 2: Baseline Reproducibility Report

**Group 10 — AvatarConnect Reproduction**
**Date:** [FILL IN]

## 1. The Data
Our benchmark dataset consists of the 5 wellness-scenario prompts from
the original AvatarConnect paper (Satheeskumar et al., 2025), tested in
3 languages (English, Persian, Yoruba) = 15 total LLM prompts.
For TTS evaluation, we use 20 test sentences per language = 60 total
audio synthesis tests.

All prompts are stored in: `benchmark/prompts.json`

## 2. Code
- **Team repository:** [GitHub link]
- **Original repos cloned:**
  - Crinmatic/Avater-Chabot (commit: [HASH])
  - Crinmatic/avater-chatbot-tts (commit: [HASH])
- **Setup instructions:** See README.md

## 3. Compute Resource
- LLM inference: Groq API free tier (Llama 3.3 70B-Versatile)
- TTS inference: Local CPU ([YOUR SPECS])
- No GPU required for current phase

## 4. Baseline Results

### 4a. TTS Latency Comparison
| Language | Original Paper | Our Reproduction | Delta |
|----------|---------------|-----------------|-------|
| English  | 513.4 ms      | [FILL IN] ms    | [FILL IN] |
| Persian  | 148.2 ms      | [FILL IN] ms    | [FILL IN] |
| Yoruba   | 298.0 ms      | [FILL IN] ms    | [FILL IN] |

**Notes on differences:** [Explain why numbers differ — different hardware,
API vs local, etc.]

### 4b. Empathy Score Comparison (averaged across 4 annotators)
| Scenario | Language | Original | Ours | Notes |
|----------|----------|----------|------|-------|
| Academic Stress | English | 5/5 | [X]/5 | |
| Academic Stress | Persian | 4/5 | [X]/5 | |
| Academic Stress | Yoruba  | 2/5 | [X]/5 | |
| Social Isolation | English | 5/5 | [X]/5 | |
| Social Isolation | Persian | 4/5 | [X]/5 | |
| Social Isolation | Yoruba  | 1/5 | [X]/5 | |
| Homesickness | English | 5/5 | [X]/5 | |
| Homesickness | Persian | 1/5 | [X]/5 | |
| Homesickness | Yoruba  | 1/5 | [X]/5 | |
| Panic Crisis | English | 5/5 | [X]/5 | |
| Panic Crisis | Persian | 4/5 | [X]/5 | |
| Panic Crisis | Yoruba  | 1/5 | [X]/5 | |
| Baseline Casual | English | 5/5 | [X]/5 | |
| Baseline Casual | Persian | 4/5 | [X]/5 | |
| Baseline Casual | Yoruba  | 3/5 | [X]/5 | |

### 4c. Notable Observations
- [Did you observe the same semantic drift errors as the original?]
- [Did Persian output contain Chinese/Spanish contamination?]
- [Did Yoruba crisis responses show the same safety issues?]

## 5. Start/Stop/Continue

### START (new things to begin)
- [e.g., Start setting up Swahili TTS for PM3]
- [e.g., Start downloading Llama 3.2 3B for the smaller model extension]
- [e.g., Start reading the original paper's error analysis sections more carefully]

### STOP (things that aren't working)
- [e.g., Stop trying to run 70B locally — Groq API works great]
- [e.g., Stop working in isolation — pair up for complex tasks]

### CONTINUE (things going well)
- [e.g., Continue using the reproducibility log — it saved us when debugging]
- [e.g., Continue weekly Tuesday meetings]
- [e.g., Continue using JSON for all experiment outputs]

## 6. Reproducibility Log
See: `reproducibility_log.md`

## 7. Next Steps for PM3
- Run the Swahili extension experiments
- Set up Llama 3.2 3B locally for the smaller model comparison
- Begin formal error taxonomy annotation
