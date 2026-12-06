import re
from pathlib import Path
from urllib.parse import urlsplit
import ipaddress
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

DATA_PATH = Path(__file__).parent / "data" / "training_examples.csv"

EXAMPLE_MESSAGES = {
    "Fake prize + OTP": "Congratulations! You have won ₹50,000. Verify your bank details and share your OTP immediately to claim your reward.",
    "Fake job registration fee": "Work from home job selected! Earn ₹45,000 per month. Pay ₹999 registration fee today to confirm your job. Limited seats.",
    "UPI collect request": "Your bank KYC will expire today. Click http://secure-kyc-example.test and enter your UPI PIN to avoid account block.",
    "Ordinary delivery update": "Your parcel is out for delivery today. Track your shipment in the official shopping app.",
    "Suspicious shortened link": "Your account is blocked. Verify now at bit.ly/account-check and enter your password and OTP."
}

PATTERNS = [
    (
        "Credential theft attempt",
        r"(?:(?:share|send|provide|enter|submit|reveal|bhejo|batao|देें|दें|भेजें|बताएं).{0,50}(?:otp|upi pin|password|cvv|ओटीपी|पिन)|(?:otp|upi pin|password|cvv|ओटीपी|पिन).{0,40}(?:bhejo|batao|भेजें|बताएं|share karo|send karo))",
        35,
        "The content appears to request confidential credentials."
    ),
    (
        "Urgency and account-block pressure",
        r"(?:account.{0,35}(?:block|suspend|band|बंद)|immediately|urgent|last warning|within \d+ minutes|turant|aaj hi|जल्दी|तुरंत|आज ही|खाता.{0,25}बंद)",
        22,
        "The content creates urgency or threatens account access."
    ),
    (
        "Fake prize or reward bait",
        r"\b(?:won|winner|prize|reward|lottery|free gift)\b|इनाम|लॉटरी|inaam|prize jeeta",
        18,
        "Unexpected rewards may be used to manipulate victims."
    ),
    (
        "Advance-fee or suspicious payment request",
        r"(?:registration fee|processing fee|security deposit|advance payment|pay.{0,30}(?:fee|deposit|confirm|claim)|paise bhejo|paise jama|पैसे भेजें|जमा करें)",
        25,
        "The content appears to request an upfront payment."
    ),
    (
        "KYC or banking verification lure",
        r"(?:kyc.{0,30}(?:expire|update|verify|block)|update.{0,20}kyc|bank details|verify.{0,20}(?:account|bank|identity)|केवाईसी.{0,30}(?:अपडेट|बंद))",
        18,
        "Banking verification language may be used to steal information."
    ),
    (
        "Suspicious link indicator",
        r"(?:bit\.ly|tinyurl\.com|t\.co/|cutt\.ly|\.xyz\b|\.top\b|\.click\b)",
        20,
        "The link uses a shortened address or a potentially risky domain pattern."
    ),
    (
        "Potential fake job offer",
        r"(?:guaranteed job|job selected|work from home.{0,70}(?:earn|fee|salary)|earn.{0,20}(?:daily|per day)|घर बैठे.{0,50}कमाएं|ghar baithe.{0,50}kama)",
        18,
        "The offer contains potentially deceptive employment or income claims."
    ),
    (
        "Remote access request",
        r"(?:anydesk|teamviewer|quicksupport|screen sharing|remote access|screen share karo)",
        25,
        "Remote access requests may expose sensitive information or device control."
    ),
    (
        "UPI payment manipulation",
        r"(?:upi pin.{0,35}(?:receive|refund|bhejo|batao)|(?:receive|refund).{0,45}upi pin|scan.{0,20}qr.{0,30}receive|qr scan karo.{0,30}paise)",
        30,
        "Receiving money normally does not require entering or sharing a UPI PIN."
    ),
    (
        "Potential impersonation",
        r"(?:digital arrest|police custody|customs officer|arrest warrant|डिजिटल अरेस्ट|गिरफ्तारी वारंट)",
        25,
        "The content contains language associated with authority impersonation scams."
    )
]
def _train_model():
    try:
        df = pd.read_csv(DATA_PATH)
        if len(df) < 10 or not {"text", "label"}.issubset(df.columns):
            return None
        model = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True, strip_accents="unicode", sublinear_tf=True)),
            ("clf", LogisticRegression(max_iter=500, class_weight="balanced", random_state=42))
        ])
        model.fit(df["text"].astype(str), df["label"].astype(int))
        return model
    except Exception:
        return None

MODEL = _train_model()

def analyze_content(text: str, content_type: str = "Message / SMS"):
    text = text.strip()
    lower = text.lower()
    signals = []
    rule_score = 0
    for title, pattern, points, detail in PATTERNS:
        if re.search(pattern, lower, flags=re.IGNORECASE):
            signals.append({"title": title, "detail": detail})
            rule_score += points

        # Improved URL risk analysis
    # URLs are analyzed without opening or fetching them.

    urls = re.findall(
        r"(?:https?://|www\.)[^\s<>\"']+",
        text,
        flags=re.I
    )

    detected_url_signals = set()

    def add_url_signal(title, detail, points):
        nonlocal rule_score

        if title not in detected_url_signals:
            signals.append({
                "title": title,
                "detail": detail
            })
            rule_score += points
            detected_url_signals.add(title)

    for url in urls:
        cleaned = url.rstrip(".,);]")

        if not cleaned.lower().startswith(("http://", "https://")):
            cleaned = "https://" + cleaned

        try:
            parsed = urlsplit(cleaned)
            host = (parsed.hostname or "").lower().rstrip(".")
        except ValueError:
            add_url_signal(
                "Malformed URL",
                "The URL could not be parsed reliably.",
                15
            )
            continue

        if not host:
            continue

        try:
            ipaddress.ip_address(host)

            add_url_signal(
                "IP-address based URL",
                "The link uses an IP address instead of a recognizable domain.",
                20
            )
        except ValueError:
            pass

        if parsed.scheme == "http":
            add_url_signal(
                "Unencrypted HTTP connection",
                "The link uses HTTP rather than HTTPS.",
                10
            )

        if parsed.username is not None:
            add_url_signal(
                "Potentially misleading URL",
                "The URL contains user information that may disguise its actual destination.",
                25
            )

        if host.count("-") >= 2 or len(host) > 40:
            add_url_signal(
                "Unusual domain structure",
                "The domain has an unusual structure. Verify its ownership independently.",
                12
            )

        if "xn--" in host:
            add_url_signal(
                "Internationalized domain encoding",
                "Encoded domains may sometimes be used for lookalike websites.",
                15
            )

        if re.search(
            r"(verify|login|update|kyc|password|account|secure)",
            host + parsed.path,
            flags=re.I
        ):
            add_url_signal(
                "Sensitive account-related URL",
                "The URL contains account or verification-related terms. Verify the destination before entering information.",
                10
            )

    rule_score = min(rule_score, 100)
    ml_probability = int(round(MODEL.predict_proba([text])[0][1] * 100)) if MODEL is not None else 0
        # Hybrid risk scoring
        # Improved hybrid risk scoring
    if MODEL is not None:
        weighted_score = round(
            rule_score * 0.50 +
            ml_probability * 0.50
        )

        # Preserve strong evidence from either engine
        score = max(
            weighted_score,
            round(rule_score * 0.85)
        )

        # ML-based contextual risk
        if ml_probability >= 75:
            score = max(score, 60)
        elif ml_probability >= 60:
            score = max(score, 45)

    else:
        score = rule_score

    # Evidence-based minimum risk levels
    signal_titles = {signal["title"] for signal in signals}

    if (
        "Credential theft attempt" in signal_titles
        and "Urgency and account-block pressure" in signal_titles
    ):
        score = max(score, 70)

    if (
        "Potential fake job offer" in signal_titles
        and "Advance-fee or suspicious payment request" in signal_titles
    ):
        score = max(score, 70)

    if (
        "Credential theft attempt" in signal_titles
        and "UPI payment manipulation" in signal_titles
    ):
        score = max(score, 80)

    if "Potentially misleading URL" in signal_titles:
        score = max(score, 55)
        # Strong individual warning signals
    if "Credential theft attempt" in signal_titles:
        score = max(score, 45)

    if "Remote access request" in signal_titles:
        score = max(score, 40)

    if "UPI payment manipulation" in signal_titles:
        score = max(score, 55)

    if "Potential impersonation" in signal_titles:
        score = max(score, 45)
    score = max(0, min(100, score))
    rule_score

    if score >= 70:
        label = "High scam risk"
        summary = "Several strong warning signs are present. Do not click links, share credentials or send money until independently verified."
        action = "Stop interacting. Do not pay or share OTP/PIN/password. Verify using the official organization app or phone number."
    elif score >= 40:
        label = "Suspicious"
        summary = "Some warning signs are present. Pause and verify the sender, request and domain through an independent trusted channel."
        action = "Do not act yet. Verify the request independently and avoid opening unexpected links."
    else:
        label = "Lower detected risk"
        summary = "Few known scam indicators were found in the supplied text. Scams can still be subtle or context-dependent."
        action = "Continue cautiously. Confirm unexpected requests through official channels; never share OTPs or UPI PINs."

    tips = [
        "Do not share OTPs, UPI PINs, passwords, CVV or remote-access permissions.",
        "Do not use contact details or links contained in a suspicious message; find the official channel yourself.",
        "If money has been lost in India, call 1930 promptly and report at cybercrime.gov.in.",
    ]
    if content_type == "Website URL" or urls:
        tips.insert(0, "Do not enter credentials or payment details on the linked page. Check the exact domain independently.")
    if re.search(r"(job|salary|work from home|नौकरी)", lower):
        tips.insert(0, "Check the employer's official careers page and never pay a recruiter for a job offer.")
    return {
        "risk_score": int(score), "label": label, "summary": summary, "action": action,
        "signals": signals, "tips": tips, "rule_score": int(rule_score),
        "ml_probability": int(ml_probability)
    }
