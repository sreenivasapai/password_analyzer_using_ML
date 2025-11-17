import re
import random
import string
import math
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

# ------------------- Feature Extraction -------------------
COMMON_WORDS = {"password","admin","letmein","welcome","qwerty","abc123","iloveyou","123456"}

def char_classes(pw):
    return {
        "len": len(pw),
        "lower": sum(1 for c in pw if c.islower()),
        "upper": sum(1 for c in pw if c.isupper()),
        "digits": sum(1 for c in pw if c.isdigit()),
        "special": sum(1 for c in pw if not c.isalnum()),
    }

def contains_common(pw):
    pw_lower = pw.lower()
    return int(any(w in pw_lower for w in COMMON_WORDS))

def entropy_estimate(pw):
    s = 0
    if any(c.islower() for c in pw): s += 26
    if any(c.isupper() for c in pw): s += 26
    if any(c.isdigit() for c in pw): s += 10
    if any(not c.isalnum() for c in pw): s += 32
    if s == 0: return 0.0
    return len(pw) * math.log2(s)

def extract_features(pw):
    cc = char_classes(pw)
    features = {
        "len": cc["len"],
        "lower": cc["lower"],
        "upper": cc["upper"],
        "digits": cc["digits"],
        "special": cc["special"],
        "variety": sum(1 for v in [cc["lower"], cc["upper"], cc["digits"], cc["special"]] if v>0),
        "entropy": entropy_estimate(pw),
        "contains_common": contains_common(pw)
    }
    return features

# ------------------- Generate Synthetic Data -------------------
def gen_weak():
    patterns = [
        lambda: "password" + str(random.randint(1,999)),
        lambda: random.choice(["1234","123456","qwerty","letmein","admin"]),
    ]
    return random.choice(patterns)()

def gen_strong():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(chars) for _ in range(random.randint(10,16)))

def build_dataset(n=2000):
    rows=[]
    for _ in range(n//2):
        p=gen_weak(); f=extract_features(p); f["label"]=0; rows.append(f)
    for _ in range(n//2):
        p=gen_strong(); f=extract_features(p); f["label"]=1; rows.append(f)
    return pd.DataFrame(rows)

# ------------------- Train Model -------------------
df = build_dataset()
X = df[["len","lower","upper","digits","special","variety","entropy","contains_common"]]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)
print(classification_report(y_test, y_pred))

# ------------------- Save Model -------------------
joblib.dump(clf, "password_model.pkl")
print("✅ Model saved as password_model.pkl")
