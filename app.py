from flask import Flask, render_template, request
import joblib

# Create Flask App
app = Flask(__name__)

# Load Trained Machine Learning Model
model = joblib.load("model.pkl")


# -----------------------------
# Home Page
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------
# Prediction Route
# -----------------------------
@app.route("/predict", methods=["POST"])
def predict():

    try:

        # Get Hours from HTML Form
        hours = float(request.form["Hours"])

        # Validation
        if hours < 0:

            return render_template(
                "index.html",
                error="❌ Study hours cannot be negative."
            )

        if hours > 24:

            return render_template(
                "index.html",
                error="❌ Study hours cannot be greater than 24."
            )

        # Predict Marks
        prediction = model.predict([[hours]])

        prediction = round(float(prediction[0]), 2)

        # Return Result
        return render_template(
            "index.html",
            prediction=prediction,
            hours=hours
        )

    except ValueError:

        return render_template(
            "index.html",
            error="⚠ Please enter a valid number."
        )


# -----------------------------
# Reset Button
# -----------------------------
@app.route("/reset")
def reset():

    return render_template("index.html")


# -----------------------------
# Run Flask
# -----------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)