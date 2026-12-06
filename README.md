# 🛡️ AI Scam Shield
**Detect. Explain. Prevent.**

A hackathon MVP for assessing suspicious SMS messages, emails, website links, job offers and digital payment requests, with a focus on common Indian scam patterns.

## Features
- Hybrid assessment: transparent scam-indicator rules + local TF-IDF / Logistic Regression baseline.
- Risk score (0–100) with High scam risk / Suspicious / Lower detected risk labels.
- Explainable signals and practical safety recommendations.
- Indian-context patterns: OTP, UPI PIN, KYC, fake jobs, prize bait and advance fees.
- No paid AI API key and no external URL fetching.
- Streamlit interface with English and Hindi safety context.

## Run locally
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Push this repository to GitHub.
2. Sign in to https://share.streamlit.io/ with GitHub.
3. Create an app and select this repository.
4. Set the main file path to `app.py`.
5. Deploy. No secrets or paid API keys are required.

## Project structure
```text
ai-scam-shield/
├── app.py
├── detector.py
├── requirements.txt
├── README.md
├── data/
│   └── training_examples.csv
└── tests/
    └── test_detector.py
```

## Important limitations
- The included training data is a small illustrative dataset created for this prototype. It is not a representative production dataset and the ML probability is not a calibrated real-world fraud probability.
- Rule matches and the classifier output are indicators, not proof. A low score does not mean a message or website is safe.
- The app does not fetch, open, sandbox, or reputation-check submitted URLs. URL checks are limited to visible text/domain heuristics.
- Hindi support is currently strongest for common scam keywords and safety guidance; multilingual classification needs a larger, reviewed dataset.
- This is an educational hackathon prototype, not a substitute for bank, law-enforcement or professional security tools.

## Safety
Never paste real OTPs, passwords, UPI PINs, full card details or other sensitive information into a demo. If you experience financial cyber fraud in India, call **1930** promptly and report at https://cybercrime.gov.in/.
