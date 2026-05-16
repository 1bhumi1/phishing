from flask import Flask, render_template, request
import pickle
from feature import get_features

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    url = request.form['url']
    
    features = get_features(url)
    prediction = model.predict([features])[0]

    if prediction == 1:
        result = "❌ Phishing Website Detected"
    else:
        result = "✅ Legitimate Website"

    return render_template('result.html', result=result, url=url)

if __name__ == "__main__":
    app.run(debug=True)