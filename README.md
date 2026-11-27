# RiskLens — File Activity Anomaly Detection & Risk Scoring

A Python-based interactive dashboard for detecting anomalous user activity and generating risk levels from system log data.

## Overview

RiskLens uses supervised and unsupervised machine learning to identify unusual activity in system log records and provide a simple risk assessment.

The application processes uploaded CSV activity data and presents anomaly counts, risk score, risk level, and the department with the most anomalous activity.

## How It Works

1. Upload a CSV file containing system activity records.
2. Preprocess the activity data for model input.
3. Apply Random Forest and Isolation Forest for anomaly detection.
4. Combine the model outputs to identify anomalous records.
5. Calculate a risk score based on the proportion of anomalous records.
6. Classify the overall activity level as Low, Medium, or High risk.
7. Export the analysis results as an Excel report.

## Machine Learning

- **Random Forest** — supervised classification
- **Isolation Forest** — unsupervised anomaly detection
- Combined decision logic for anomaly identification
- Risk scoring based on detected anomalous activity

## Tech Stack

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- OpenPyXL

## Dashboard

The Streamlit dashboard provides an interactive interface for uploading activity data, running anomaly detection, viewing risk indicators, and exporting the analysis report.

![RiskLens Dashboard](screenshots/dashboard.png)

## Project Structure

```text
RiskLens-Anomaly-Detection/
├── README.md
├── app.py
└── screenshots/
    └── dashboard.png
```

## Notes

- The trained model files are not included in this repository.
- The application expects `model_rf.pkl` and `model_if.pkl` to be available locally.
- This is an academic project exploring anomaly detection and risk-scoring techniques and is not intended as a production monitoring system.

## Future Improvements

- Real-time log ingestion
- Improved preprocessing pipelines
- Advanced anomaly detection approaches
- Automated alerting for high-risk activity
- Support for larger-scale log processing
