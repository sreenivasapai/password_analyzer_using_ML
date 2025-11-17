from flask import Flask, request, jsonify, render_template
import joblib
import math
import random
import string

app = Flask(__name__)

# Load the trained model
model = joblib.load("password_model.pkl")

def entropy_estimate(pw):
    s = 0
    if any(c.islower() for c in pw): s += 26
    if any(c.isupper() for c in pw): s += 26
    if any(c.isdigit() for c in pw): s += 10
    if any(not c.isalnum() for c in pw): s += 32
    if s == 0: return 0.0
    return len(pw) * math.log2(s)

def extract_features(pw):
    lower = sum(1 for c in pw if c.islower())
    upper = sum(1 for c in pw if c.isupper())
    digits = sum(1 for c in pw if c.isdigit())
    special = sum(1 for c in pw if not c.isalnum())
    variety = sum(1 for v in [lower, upper, digits, special] if v > 0)
    entropy = entropy_estimate(pw)
    contains_common = int(any(w in pw.lower() for w in ["password", "admin", "qwerty", "1234"]))
    return [[len(pw), lower, upper, digits, special, variety, entropy, contains_common]]

def suggest_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(chars) for _ in range(random.randint(12, 18)))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    data = request.get_json()
    pw = data["password"]
    features = extract_features(pw)
    strength = model.predict(features)[0]
    proba = model.predict_proba(features)[0][1]
    result = {
        "strength": "Strong" if strength == 1 else "Weak",
        "score": round(proba * 100, 2),
        "suggestion": suggest_password()
    }
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
