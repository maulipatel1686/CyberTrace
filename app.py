from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")
@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/fraud")
def fraud():
    return render_template("fraud.html")


@app.route("/analyze")
def analyze_page():
    return render_template("analyze.html")


@app.route("/laws")
def laws():
    return render_template("laws.html")


@app.route("/safety")
def safety():
    return render_template("safety.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()

    fraud_type = data.get("fraud_type", "")
    description = data.get("description", "").lower()

    risk_level = "Medium Risk"
    indicators = []
    safety = []

    if fraud_type == "Fake QR Code":
        risk_level = "High Risk"
        indicators = [
            "Unknown QR code source",
            "Payment destination was not verified",
            "User was asked to scan a suspicious QR code"
        ]
        safety = [
            "Do not scan unknown QR codes",
            "Verify the receiver name before payment",
            "Never enter your UPI PIN to receive money"
        ]

    elif fraud_type == "Payment Request":
        risk_level = "High Risk"
        indicators = [
            "Unexpected payment request",
            "Unknown sender",
            "Pressure to approve the transaction"
        ]
        safety = [
            "Reject unexpected collect requests",
            "Verify the sender before approving",
            "Never share your UPI PIN or OTP"
        ]

    elif fraud_type == "Phishing Link":
        risk_level = "High Risk"
        indicators = [
            "Suspicious or unknown link",
            "Request for sensitive information",
            "Possible fake payment or login page"
        ]
        safety = [
            "Do not open suspicious links",
            "Use the official banking or UPI application",
            "Never enter your UPI PIN on an unknown website"
        ]

    elif fraud_type == "Fake Customer Care":
        risk_level = "High Risk"
        indicators = [
            "Caller claimed to be customer support",
            "Request for OTP, PIN or banking information",
            "Unverified contact number"
        ]
        safety = [
            "Use only official customer-care numbers",
            "Never share OTP or UPI PIN",
            "End suspicious calls and verify independently"
        ]

    elif fraud_type == "Fake Cashback":
        risk_level = "High Risk"
        indicators = [
            "Unverified cashback or reward offer",
            "Request to click a link or approve payment",
            "Offer creates urgency"
        ]
        safety = [
            "Verify cashback offers through the official app",
            "Do not approve unknown payment requests",
            "Never share OTP or UPI PIN"
        ]

    else:
        risk_level = "Medium Risk"
        indicators = ["Incident details require further verification"]
        safety = [
            "Do not share OTP or UPI PIN",
            "Verify the transaction independently",
            "Contact your bank through official channels if needed"
        ]

    if description:
        indicators.append("User-provided incident description was considered")

    result = {
        "fraud_type": fraud_type,
        "risk_level": risk_level,
        "indicators": indicators,
        "safety": safety,
        "legal_relevance": "The incident may have cybercrime and financial-fraud legal relevance. Preserve transaction details, screenshots and other evidence for reporting."
    }

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)