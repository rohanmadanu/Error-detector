# Confident Error Detector: Catching Self-Contradictions

[![Python](https://img.shields.io/badge/Python-3.14+-blue.svg)](https://www.python.org/)
[![API](https://img.shields.io/badge/API-Groq-orange.svg)](https://groq.com/)
[![Model](https://img.shields.io/badge/Model-Llama_3.3_70B-green.svg)](https://ai.meta.com/llama/)

**Applicant:** Rohan Madanu  
**Assignment:** AI / ML Engineering - Catch the Confident Error (Proto Fine Pvt Ltd)  
**Walkthrough Video:** [Insert Video Link Here]

## 📌 Overview
Traditional evaluation frameworks easily catch obvious hallucinations, but they struggle with "confident errors"—fluent, highly plausible, and grammatically flawless statements that are structurally flawed. 

This repository implements an automated logical auditing pipeline designed specifically to catch **internal self-contradictions**. By isolating internal consistency from external fact-checking, a secondary LLM is forced to act strictly as a deterministic logical engine via constraint-heavy prompting and structured JSON schema enforcement.

## 🏗️ Architecture & Key Decisions
1. **Domain Isolation:** The evaluator is explicitly instructed to ignore real-world factual accuracy. Its context is strictly bounded to the user's input text. This eliminates parametric memory drag and prevents the model from hallucinating "facts" to justify an error.
2. **Inference Engine:** Powered by the `llama-3.3-70b-versatile` model via the **Groq API**. The high parameter count handles complex logical parsing, while Groq's LPU architecture ensures near-instant execution suitable for CI/CD middleware.
3. **Structured Schema Enforcement:** The prompt mandates a strict JSON return format (`has_contradiction: boolean`, `reason: string`). This allows seamless integration into automated pipelines without relying on fragile regex text parsing.
4. **Temporal Shift Tolerance:** A major engineering milestone was explicit negative constraints. Initially, the AI evaluator falsely flagged chronological state updates (e.g., a firewall policy changing over time) as contradictions. The prompt was refactored to recognize temporal markers, drastically reducing false positive risk.

## 📂 Project Structure
```text
confident-error-detector/
│
├── README.md               # Project documentation
├── requirements.txt        # Python dependencies
├── main.py                 # Core execution script & test suite runner
└── prompt_templates.py     # System instructions and logical constraints
