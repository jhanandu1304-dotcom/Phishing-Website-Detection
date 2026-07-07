from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("phishing_model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    if "file" not in request.files:
        return "No file uploaded."

    file = request.files["file"]

    try:
        df = pd.read_csv(file)

        if "url" in df.columns:
            website_names = df["url"]
        else:
            website_names = pd.Series(range(1, len(df) + 1))

        X = df.copy()

        if "url" in X.columns:
            X = X.drop(columns=["url"])

        if "status" in X.columns:
            X = X.drop(columns=["status"])

        prediction = model.predict(X)

        prediction_labels = [
            "Legitimate Website" if p == 0 else "Phishing Website"
            for p in prediction
        ]

        result = pd.DataFrame({
            "Website": website_names,
            "Prediction": prediction_labels
        })

        result.to_csv("static/predictions.csv", index=False)

        total = len(result)
        phishing = (prediction == 1).sum()
        legitimate = (prediction == 0).sum()

        return render_template(
            "index.html",
            table=result.head(100).to_html(
                classes="table table-bordered table-striped",
                index=False
            ),
            total=total,
            phishing=phishing,
            legitimate=legitimate
        )

    except Exception as e:
        return str(e)


if __name__ == "__main__":
    app.run(debug=True)