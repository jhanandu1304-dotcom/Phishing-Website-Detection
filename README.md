Phishing Website Detection using Machine Learning

A Machine Learning-based web application that detects whether a website is Legitimate or Phishing using the XGBoost classification algorithm. The application is built with Flask and provides predictions through a simple web interface along with SHAP Explainability to understand the model's decisions.



 Project Overview

Phishing attacks are one of the most common cybersecurity threats, where malicious websites imitate legitimate websites to steal sensitive information such as usernames, passwords, and banking details.

This project uses an XGBoost Machine Learning model trained on website-based features to accurately classify websites as either:

Legitimate Website
Phishing Website

Users can upload a CSV dataset, receive predictions instantly, download the prediction results, and visualize model explanations using SHAP.

Features

- Upload CSV file for prediction
- Detect phishing websites using XGBoost
- Display prediction results in a table
- Download prediction results as CSV
- SHAP Summary Plot
- SHAP Feature Importance Plot
- Simple Flask Web Interface
- Fast and Accurate Predictions

Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- SHAP
- Matplotlib
- HTML
- CSS
- Bootstrap

Dataset Information

Dataset Name: Refined Phishing Dataset
Total Records:11,430
Total Features: 87
Target Column: status

Target Labels

| Label | Meaning            |
|-------|--------------------|
| 0     | Legitimate Website |
| 1     | Phishing Website   |


Machine Learning Pipeline

1. Data Collection
2. Data Preprocessing
3. Feature Engineering
4. Feature Selection
5. Train XGBoost Model
6. Model Evaluation
7. SHAP Explainability
8. Flask Deployment

Model Performance

| Metric    | Score  |
|-----------|--------|
| Accuracy  | 96.63% |
| Precision | 96.11% |
| Recall    | 97.20% |
| F1-Score  | 96.65% |
| ROC-AUC   | 99.36% |

The XGBoost model achieved excellent classification performance, making it highly effective for phishing website detection.

 Project Structure

Phishing-Website-Detection/
│
├── app.py
├── explain.py
├── phishing_model.pkl
├── README.md
├── requirements.txt
│
├── dataset/
│   └── Refined_Phishing_Dataset.csv
│
├── static/
│   ├── predictions.csv
│   ├── shap_summary.png
│   └── shap_feature_importance.png
│
├── templates/
│   └── index.html
│
└── screenshots/
    ├── home.png
    ├── upload.png
    ├── prediction.png
    ├── download.png
    ├── shap_summary.png
    └── shap_feature_importance.png


Installation

Clone the Repository

bash
git clone https://github.com/YOUR_USERNAME/Phishing-Website-Detection.git
```

Navigate to the Project Folder

bash
cd Phishing-Website-Detection

Install Required Libraries

bash
pip install -r requirements.txt

Run the Flask Application

bash
python app.py

Open your browser and visit:
http://127.0.0.1:5000/

How to Use

1. Launch the Flask application.
2. Open the application in your browser.
3. Upload a CSV file containing website features.
4. Click Upload & Predict.
5. View prediction results.
6. Download the prediction CSV.
7. Explore the SHAP Summary Plot and Feature Importance Plot.

Application Screenshots

Home Page

![Home](screenshots/home.png)

Upload Dataset

![Upload](screenshots/upload.png)
Upload & Predict

![Prediction](screenshots/upload_prediction.png)
Prediction Results

![Results](screenshots/prediction_results.png)
Download Prediction CSV

![Download](screenshots/download_predictions.png)

SHAP Summary Plot

![SHAP Summary](screenshots/shap_summary.png)


SHAP Feature Importance Plot

![Feature Importance](screenshots/shap_feature_importance.png)

Model Explainability

The project uses SHAP (SHapley Additive Explanations) to explain the predictions made by the XGBoost model.

Two visualizations are generated:

- SHAP Summary Plot
- SHAP Feature Importance Plot

These plots show which features contribute the most to phishing website detection, improving the transparency and interpretability of the model.

Future Improvements

- Real-time URL prediction without CSV upload
- REST API support
- User Authentication
- Database Integration
- Interactive Dashboard
- Cloud Deployment (Render/AWS/Azure)
- Dark Mode Interface
- Prediction History

Developer

Nandini Jha

Aspiring Data Analyst | Machine Learning Enthusiast | Python Developer


Connect with Me

GitHub:https://github.com/jhanandu1304-dotcom

LinkedIn:https://www.linkedin.com/in/nandani-jha-5a80a2282


License

This project is intended for educational and learning purposes.