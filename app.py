from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

model = pickle.load(open("fraud_model.pkl", "rb"))

@app.route("/")
def home():
    return "Fraud Detection API is running"

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    prediction = model.predict([[
        data["amount"],
        data["location_change"],
        data["device_change"],
        data["night"]
    ]])[0]

    result = "Fraud" if prediction == 1 else "Safe"

    return jsonify({"prediction": result})

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
