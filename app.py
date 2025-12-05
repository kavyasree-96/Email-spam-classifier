from flask import Flask, render_template, request
import pickle
from sklearn.feature_extraction.text import CountVectorizer

# Load trained model and vectorizer
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    if request.method == "POST":
        message = request.form["email_text"]
        message_vectorized = vectorizer.transform([message])
        pred = model.predict(message_vectorized)[0]
        prediction = "Spam" if pred == 1 else "Ham"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)

import os
model_path = os.path.join(os.path.dirname(__file__), "spam_model.pkl")
model = pickle.load(open(model_path, "rb"))
