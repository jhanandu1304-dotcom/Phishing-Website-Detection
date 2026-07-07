import joblib
import pandas as pd
import shap
import matplotlib.pyplot as plt

model = joblib.load("phishing_model.pkl")

print("Model loaded sucessfully!")

df = pd.read_csv("dataset/Refined_Phishing_Dataset.csv")
print("Dataset loaded sucessfully!")

X = df.drop(columns=["url","status"])

print("Dataset Shape:", X.shape)

explainer = shap.TreeExplainer(model)

shap_values = explainer.shap_values(X)

print("Calculating SHAP values....")

print("SHAP Values Generated!")

plt.figure(figsize=(12,8))

shap.summary_plot(
    shap_values,
    X,
    show=False
)

plt.savefig(
    "static/shap_summary.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("SHAP Summary Pot Saved!")

plt.figure(figsize=(12,8))

shap.summary_plot(
shap_values,
    X,
    plot_type="bar",
    show=False

)

plt.savefig(
    "static/shap_feature_importance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("SHAO Feature Importance Plot Saved!")