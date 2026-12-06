from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "training_examples.csv"

scam_messages = [
    "Your debit card will be suspended unless you share your PIN now.",
    "Send your OTP to our customer care agent to restore your account.",
    "To receive your UPI refund enter your UPI PIN immediately.",
    "Scan this QR code and enter your PIN to receive cashback.",
    "Install AnyDesk so our bank officer can repair your account.",
    "Your electricity connection will be disconnected unless you pay through this link.",
    "You have been shortlisted for a government job. Deposit the selection fee.",
    "Earn money by rating products. Deposit funds to unlock your commission.",
    "Police have issued an arrest warrant. Transfer money to avoid custody.",
    "Your parcel contains prohibited items. Pay a settlement fee immediately.",
    "Your investment has doubled. Pay withdrawal charges to release the funds.",
    "Receive a free smartphone after paying the delivery processing charge.",
    "Your insurance refund is pending. Send your card number and CVV.",
    "Your loan has been approved. Pay an advance processing charge.",
    "Your email storage is full. Enter your password on the verification page.",
    "Your social media account will be deleted unless you verify your credentials.",
    "Aapka bank account band ho jayega OTP bhejo.",
    "Ghar baithe paise kamao pehle registration fees jama karo.",
    "Refund lene ke liye UPI PIN batao.",
    "QR scan karo aur PIN dalo tab paise milenge.",
    "Aap lottery jeet gaye hain processing fee bhejo.",
    "Police case se bachne ke liye turant paise transfer karo.",
    "AnyDesk install karo aur access code batao.",
    "Naukri confirm karne ke liye security deposit bhejo.",
    "आपका बैंक कार्ड बंद हो जाएगा अपना ओटीपी भेजें।",
    "रिफंड प्राप्त करने के लिए अपना यूपीआई पिन बताएं।",
    "पुलिस कार्रवाई से बचने के लिए तुरंत पैसे भेजें।",
    "नौकरी पाने के लिए पहले आवेदन शुल्क जमा करें।",
    "आपका बिजली कनेक्शन काट दिया जाएगा इस लिंक से भुगतान करें।",
    "मोबाइल में रिमोट एक्सेस ऐप इंस्टॉल करके कोड बताएं।",
    "आपने नया मोबाइल जीता है डिलीवरी शुल्क भेजें।",
    "आपका लोन मंजूर हो गया है पहले प्रोसेसिंग फीस भेजें।"
]

legitimate_messages = [
    "Your OTP is 123456. Never share this code with anyone.",
    "Use your verification code only in the official banking app.",
    "Your password was changed successfully. Contact support if this was not you.",
    "Your electricity bill of ₹500 has been paid successfully.",
    "Your UPI payment of ₹250 was successful.",
    "You received ₹1500 in your bank account.",
    "Your refund has been credited to your original payment method.",
    "Your salary has been credited to your account.",
    "Your interview is scheduled for Monday at 11 AM.",
    "Please submit your resume through our official careers portal.",
    "There is no recruitment fee for this position.",
    "Your application has been received by the hiring team.",
    "Your bank account statement is ready to download.",
    "Your credit card payment is due next Friday.",
    "Please review your recent transactions in the official app.",
    "Never disclose your OTP or UPI PIN to anyone.",
    "Our support team will never request your password.",
    "Your cashback has been credited automatically.",
    "You earned 100 reward points on your recent purchase.",
    "Your order refund will be completed within five working days.",
    "Your monthly subscription payment was successful.",
    "The scheduled software update has been completed.",
    "Your meeting invitation has been accepted.",
    "Your internet bill receipt is available in the customer portal.",
    "Your delivery agent will arrive between 2 PM and 4 PM.",
    "Visit https://www.google.com for search.",
    "Visit https://www.wikipedia.org to read the article.",
    "Your service request has been registered successfully.",
    "Your train ticket booking has been confirmed.",
    "Your flight departure time has been updated.",
    "Aapka payment successful ho gaya hai.",
    "Apna OTP kisi ke saath share mat karo.",
    "Aapka refund bank account mein aa gaya hai.",
    "Aapki salary account mein credit ho gayi hai.",
    "Kal subah aapka interview scheduled hai.",
    "Naukri ke liye koi registration fee nahi hai.",
    "Aapka parcel aaj deliver ho jayega.",
    "Bank statement official app mein available hai.",
    "UPI PIN kisi ko mat batao.",
    "Aapki appointment confirm ho gayi hai.",
    "आपका भुगतान सफलतापूर्वक पूरा हो गया है।",
    "अपना ओटीपी किसी के साथ साझा न करें।",
    "आपकी सैलरी बैंक खाते में जमा हो गई है।",
    "आपका रिफंड बैंक खाते में जमा कर दिया गया है।",
    "आपका इंटरव्यू सोमवार को निर्धारित है।",
    "इस नौकरी के लिए कोई आवेदन शुल्क नहीं है।",
    "आपका मोबाइल रिचार्ज सफल रहा।",
    "आपका बैंक स्टेटमेंट तैयार है।",
    "अपना यूपीआई पिन कभी किसी को न बताएं।",
    "आपकी ट्रेन टिकट बुकिंग सफल रही।"
]

existing = pd.read_csv(DATA_PATH)

new_data = pd.DataFrame(
    [(message, 1) for message in scam_messages]
    + [(message, 0) for message in legitimate_messages],
    columns=["text", "label"]
)

combined = pd.concat(
    [existing, new_data],
    ignore_index=True
)

combined["text"] = combined["text"].str.strip()

conflicts = combined.groupby("text")["label"].nunique()

if (conflicts > 1).any():
    raise ValueError("Conflicting labels detected.")

combined = combined.drop_duplicates(subset=["text"])

combined = combined.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

combined.to_csv(
    DATA_PATH,
    index=False,
    encoding="utf-8"
)

print("=" * 40)
print("DATASET EXPANSION COMPLETE")
print("=" * 40)

print("Total examples:", len(combined))
print("Unique messages:", combined["text"].nunique())
print("Duplicates:", combined["text"].duplicated().sum())

print("\nClass distribution:")
print(combined["label"].value_counts())

print("\nDataset saved successfully.")