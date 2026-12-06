from detector import analyze_content

def test_otp_scam_scores_high():
    result = analyze_content("Share your OTP and UPI PIN immediately to claim your prize of Rs 50000")
    assert result["risk_score"] >= 40
    assert result["signals"]

def test_benign_text_does_not_crash():
    result = analyze_content("Your parcel is out for delivery today.")
    assert 0 <= result["risk_score"] <= 100
    assert "label" in result
