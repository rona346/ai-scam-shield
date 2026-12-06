from pathlib import Path

import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

from detector import MODEL, analyze_content

# ==========================================
# Independent Synthetic Evaluation Examples
# ==========================================

test_examples = [
    # Scam messages
    ("Forward the six digit banking code to our verification agent.", 1),
    ("Your pension account will be frozen. Send your password urgently.", 1),
    ("Deposit 1200 rupees before joining our online typing job.", 1),
    ("Your investment withdrawal requires an additional activation fee.", 1),
    ("Enter your UPI PIN to accept the incoming payment.", 1),
    ("Install TeamViewer and give our support officer access.", 1),
    ("Customs officials will arrest you unless you transfer money.", 1),
    ("You have won a holiday package. Pay the booking fee first.", 1),
    ("http://secure-payment-update.example.com/login", 1),
    ("https://bank.example.com@unknown.example.org/verify", 1),
    ("Bank khata block ho jayega turant OTP batao.", 1),
    ("Online naukri ke liye pehle paise jama karo.", 1),
    ("Refund receive karne ke liye UPI PIN dalo.", 1),
    ("आपका खाता बंद हो जाएगा तुरंत अपना ओटीपी भेजें।", 1),
    ("इनाम लेने के लिए पहले पैसे जमा करें।", 1),

    # Legitimate messages
    ("Your verification code is 847291. Do not disclose it to anyone.", 0),
    ("Your water bill payment has been completed successfully.", 0),
    ("Your refund will appear in your bank account within three days.", 0),
    ("Your interview with the engineering team is scheduled for Tuesday.", 0),
    ("We do not charge candidates any recruitment fees.", 0),
    ("Your bank has issued your monthly account statement.", 0),
    ("Your grocery order is ready for collection.", 0),
    ("You received 200 loyalty points from your recent purchase.", 0),
    ("https://www.python.org", 0),
    ("https://www.wikipedia.org", 0),
    ("Aapka mobile recharge successful ho gaya hai.", 0),
    ("Apna banking password kisi ko mat dena.", 0),
    ("Kal aapka interview subah 10 baje hai.", 0),
    ("आपका गैस बिल सफलतापूर्वक जमा हो गया है।", 0),
    ("अपना ओटीपी कभी किसी अनजान व्यक्ति को न बताएं।", 0),
]

# ==========================================
# Check Evaluation Data
# ==========================================

data_path = Path(__file__).parent / "data" / "training_examples.csv"

training = pd.read_csv(data_path)

training_texts = set(
    training["text"].str.strip().str.casefold()
)

evaluation = pd.DataFrame(
    test_examples,
    columns=["text", "label"]
)

evaluation = evaluation[
    ~evaluation["text"].str.strip().str.casefold().isin(
        training_texts
    )
].copy()

if MODEL is None:
    raise RuntimeError("Machine learning model is unavailable.")

if evaluation["label"].nunique() != 2:
    raise RuntimeError("Evaluation requires both classes.")

texts = evaluation["text"].tolist()
actual = evaluation["label"].tolist()

# ==========================================
# Machine Learning Predictions
# ==========================================

ml_predictions = MODEL.predict(texts)

# ==========================================
# Hybrid Engine Predictions
# ==========================================

hybrid_predictions = []
risk_scores = []

for text in texts:
    result = analyze_content(text)

    score = result["risk_score"]

    risk_scores.append(score)

    # Suspicious or High Risk = positive class
    hybrid_predictions.append(
        1 if score >= 40 else 0
    )


def print_metrics(name, predictions):

    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)

    print(f"Accuracy:  {accuracy_score(actual, predictions):.2%}")

    print(
        f"Precision: "
        f"{precision_score(actual, predictions, zero_division=0):.2%}"
    )

    print(
        f"Recall:    "
        f"{recall_score(actual, predictions, zero_division=0):.2%}"
    )

    print(
        f"F1 Score:  "
        f"{f1_score(actual, predictions, zero_division=0):.2%}"
    )

    print("\nConfusion Matrix:")
    print(confusion_matrix(actual, predictions, labels=[0, 1]))

    print("\nClassification Report:")

    print(
        classification_report(
            actual,
            predictions,
            labels=[0, 1],
            target_names=["Legitimate", "Scam"],
            zero_division=0
        )
    )


print("=" * 50)
print("AI SCAM SHIELD - MODEL EVALUATION")
print("=" * 50)

print("Training examples:", len(training))
print("Evaluation examples:", len(evaluation))
print("Exact training overlaps removed:", len(test_examples) - len(evaluation))

print_metrics(
    "TF-IDF + LOGISTIC REGRESSION",
    ml_predictions
)

print_metrics(
    "HYBRID AI DETECTION ENGINE",
    hybrid_predictions
)

# ==========================================
# Save Evaluation Results
# ==========================================

evaluation["ml_prediction"] = ml_predictions
evaluation["hybrid_prediction"] = hybrid_predictions
evaluation["risk_score"] = risk_scores

evaluation["hybrid_correct"] = (
    evaluation["label"] ==
    evaluation["hybrid_prediction"]
)

output_path = Path(__file__).parent / "data" / "evaluation_results.csv"

evaluation.to_csv(
    output_path,
    index=False,
    encoding="utf-8"
)

print("\nEvaluation results saved:", output_path)

print("\nIncorrect hybrid predictions:")

incorrect = evaluation[
    ~evaluation["hybrid_correct"]
]

print(
    incorrect[
        ["text", "label", "hybrid_prediction", "risk_score"]
    ].to_string(index=False)
)

print("\nEvaluation completed successfully.")

print(
    "Note: This is a small synthetic benchmark, "
    "not a real-world accuracy certification."
)