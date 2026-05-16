import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle
from feature import get_features

# Sample URLs for training (both phishing & legit)
urls = [
    "http://192.168.1.1/login",
    "http://secure-paypal-login.com",
    "http://bank-verification-alert.com",
    "http://free-money@scam.com",
    "https://google.com",
    "https://amazon.in",
    "https://github.com",
    "https://openai.com"
]

# Labels: 1 = phishing, 0 = legitimate
labels = [1, 1, 1, 1, 0, 0, 0, 0]

# Extract features
features = [get_features(url) for url in urls]

# Convert to DataFrame
X = pd.DataFrame(features)
y = pd.Series(labels)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X, y)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved as model.pkl")