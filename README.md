# 🛡️ AI Scam Shield

### Detect. Explain. Prevent.

An AI-powered digital safety assistant designed to help users identify suspicious messages, phishing links, fraudulent job offers, and digital payment scams through hybrid machine learning and explainable threat assessment.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-red)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![API Dependency](https://img.shields.io/badge/External%20AI%20API-None-green)
![Status](https://img.shields.io/badge/Status-Live-brightgreen)

## 🚀 Live Demo

**Application:** https://ai-scam-shield.streamlit.app/

**GitHub Repository:** https://github.com/rona346/ai-scam-shield

## 🏆 Hackathon

- **Event:** PromptWars x Sphoorthy Engineering College
- **Challenge:** PromptWars 2026 — 14-Hour AI Challenge
- **Problem Statement:** AI Scam Shield
- **Platform:** Hack2Skill
- **Date:** December 6, 2026
- **Participation:** Solo
- **Developer:** Ronak Gupta

## 📌 Problem Statement

Digital scams increasingly target ordinary users through phishing messages, fraudulent websites, fake job offers, OTP theft, UPI manipulation, and social engineering.

Many users struggle to identify warning signs before sharing confidential information or making payments.

AI Scam Shield addresses this problem by providing understandable risk assessments, transparent explanations, and actionable safety recommendations.

## 💡 Our Solution

AI Scam Shield combines a locally trained machine learning classifier with a context-aware rule-based detection engine.

Instead of simply classifying content as suspicious, the application helps users understand:

- What warning signs are present?
- Why might the content be risky?
- What precautions should the user take?
- How do the machine learning and rule-based assessments contribute?

## ✨ Key Features

- Hybrid AI-powered scam detection
- TF-IDF and Logistic Regression classifier
- Context-aware threat detection rules
- Dynamic risk scoring from 0 to 100
- Interactive circular risk indicator
- Explainable threat detection cards
- Phishing URL structure analysis
- OTP, UPI and KYC fraud indicators
- Fake job and advance-fee detection
- Remote-access scam indicators
- Authority impersonation indicators
- English, Hindi and Hinglish scam-pattern checks
- Personalized safety recommendations based on detected signals
- AI transparency dashboard
- Built-in sample messages
- Responsive cybersecurity interface
- No external AI API dependency

## 🧠 System Architecture

```mermaid
flowchart TD
    A[User Input] --> B[Text Processing]
    B --> C[TF-IDF Vectorization]
    C --> D[Logistic Regression]
    B --> E[Context-Aware Rule Engine]
    B --> F[URL Risk Analysis]
    D --> G[Hybrid Risk Assessment]
    E --> G
    F --> G
    G --> H[Risk Score]
    G --> I[Explainable Threat Signals]
    G --> J[Safety Recommendations]
    H --> K[Streamlit Dashboard]
    I --> K
    J --> K
```

## ⚙️ Technology Stack

| Component            | Technology                |
| -------------------- | ------------------------- |
| Programming Language | Python                    |
| Frontend             | Streamlit                 |
| Machine Learning     | Scikit-learn              |
| NLP                  | TF-IDF                    |
| Classification       | Logistic Regression       |
| Data Processing      | Pandas                    |
| Threat Detection     | Regular Expressions       |
| URL Analysis         | urllib.parse, ipaddress   |
| Testing              | Pytest                    |
| Version Control      | Git, GitHub               |
| Deployment           | Streamlit Community Cloud |

## 📊 Dataset

The project uses a synthetic dataset created for hackathon development and experimentation.

| Parameter                     | Value |
| ----------------------------- | ----: |
| Training Examples             |   136 |
| Unique Messages               |   136 |
| Exact Duplicates              |     0 |
| Scam Examples                 |    68 |
| Legitimate Examples           |    68 |
| Class Balance                 | 50:50 |
| Synthetic Evaluation Examples |    30 |

Dataset categories include banking fraud, phishing, OTP theft,
UPI manipulation, fake employment offers, suspicious payments,
remote access requests and legitimate notifications.

## 📈 Model Evaluation

The ML classifier and hybrid detection engine were evaluated using
30 synthetic examples with no exact training-text overlap.

### Performance Comparison

| Metric    | ML Classifier | Initial Hybrid | Optimized Hybrid |
| --------- | ------------: | -------------: | ---------------: |
| Accuracy  |        80.00% |         73.33% |           80.00% |
| Precision |       100.00% |        100.00% |           90.91% |
| Recall    |        60.00% |         46.67% |           66.67% |
| F1 Score  |        75.00% |         63.64% |           76.92% |

### Optimized Hybrid Confusion Matrix

| Actual / Predicted | Legitimate | Scam |
| ------------------ | ---------: | ---: |
| Legitimate         |         14 |    1 |
| Scam               |          5 |   10 |

Hybrid optimization increased scam recall from 46.67% to 66.67%,
while introducing one false positive.

**Evaluation limitation:** The optimized results represent a small
synthetic tuning benchmark, not independent real-world validation.
The risk score is not a calibrated probability of fraud.

## 🧪 Live Application Testing

| Test Scenario               | Risk Score | Result     |
| --------------------------- | ---------: | ---------- |
| Fake Prize and OTP Scam     |     79/100 | High Risk  |
| Legitimate Delivery Message |     15/100 | Lower Risk |
| Hinglish Banking Scam       |     80/100 | High Risk  |
| Misleading Website URL      |     55/100 | Suspicious |
| Fake Job Offer              |     70/100 | High Risk  |

### Functional Testing

- [x] Public deployment
- [x] Incognito accessibility
- [x] Manual scam detection
- [x] Clear button
- [x] Empty input validation
- [x] Sample loading
- [x] Sample switching
- [x] Content type switching
- [x] Hindi scam detection
- [x] Mobile responsiveness
- [x] Automated Python tests — 2/2 passed
- [x] Python syntax validation

These checks verify selected application workflows and do not
establish comprehensive cybersecurity reliability.

## 📁 Project Structure

```text
ai-scam-shield/
├── .streamlit/
│   └── config.toml
├── data/
│   ├── training_examples.csv
│   └── evaluation_results.csv
├── tests/
│   └── test_detector.py
├── app.py
├── detector.py
├── evaluate_model.py
├── expand_dataset.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Run Locally

### Clone the repository

```bash
git clone https://github.com/rona346/ai-scam-shield.git
cd ai-scam-shield
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate on Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### Activate on macOS/Linux

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Start the application

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## 🔬 Run Model Evaluation

```bash
python evaluate_model.py
```

## ✅ Run Automated Tests

```bash
python -m pip install pytest
python -m pytest tests/ -v
```

## 🌐 Deployment

The application is deployed on Streamlit Community Cloud using
the public GitHub repository.

- Main application: `app.py`
- Branch: `main`
- Cloud Python version: 3.11
- External AI API keys: Not required

**Live application:** https://ai-scam-shield.streamlit.app/

## 🔐 Privacy and Safety

- No external AI inference API is used.
- Submitted URLs are not opened or fetched.
- The application does not intentionally persist submitted content.
- Hosting providers may process standard application and network logs.
- Never submit real passwords, OTPs, UPI PINs or card details.

## ⚠️ Current Limitations

- The training dataset is small and synthetic.
- Some training messages contain similar patterns.
- The model can miss unfamiliar or sophisticated scams.
- False positives and false negatives remain possible.
- Hindi and Hinglish coverage is limited to supported patterns
  and the available training data.
- URL checks are heuristic and do not include reputation databases,
  malware scanning or live website inspection.
- The risk score is not a verified probability of fraud.
- This application is a hackathon prototype, not a production-grade
  cybersecurity system.

## 🔮 Future Scope

- Larger, independently reviewed scam datasets
- Improved multilingual NLP
- Independent real-world model evaluation
- Optional threat intelligence integration
- Improved context and social engineering detection
- Browser extension and mobile application

## 🇮🇳 Cyber Safety Resources

If you experience financial cyber fraud in India:

- Cybercrime Helpline: **1930**
- National Cyber Crime Reporting Portal: https://cybercrime.gov.in/

## 👨‍💻 Developer

**Ronak Gupta**

Built as a solo project for PromptWars x Sphoorthy Engineering College,
using ChatGPT-assisted development, VS Code, Python, Machine Learning
and Streamlit.

GitHub: https://github.com/rona346

---

### 🛡️ Think Before You Click.

**AI Scam Shield — Detect. Explain. Prevent.**
