import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Dataset
data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Marks": [20, 30, 40, 50, 60, 70, 80, 90]
}

df = pd.DataFrame(data)

# Features (Input)
X = df[["Hours"]]

# Target (Output)
y = df["Marks"]

# Train Model
model = LinearRegression()
model.fit(X, y)

# Save Model
joblib.dump(model, "model.pkl")

print("✅ Model Saved Successfully!")