import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os
import matplotlib.pyplot as plt
from io import BytesIO

st.set_page_config(page_title="RiskLens", layout="centered")

st.title("RiskLens")
st.write("File activity anomaly detection and risk scoring")

rf_model_path = "model_rf.pkl"
if_model_path = "model_if.pkl"

if not os.path.exists(rf_model_path) or not os.path.exists(if_model_path):
    st.error("Required model files are missing.")
    st.stop()

rf_model = pickle.load(open(rf_model_path, "rb"))
if_model = pickle.load(open(if_model_path, "rb"))

uploaded_file = st.file_uploader(
    "Upload Activity Log",
    type="csv"
)

if uploaded_file is not None:

    data = pd.read_csv(uploaded_file)

    X = data.drop(
        "is_malicious",
        axis=1,
        errors="ignore"
    )

    for column in X.columns:
        if X[column].dtype == "object":
            X[column] = X[column].astype("category").cat.codes

    if st.button("Run"):

        rf_predictions = rf_model.predict(X)

        if_predictions = if_model.predict(X)
        if_predictions = np.where(
            if_predictions == -1,
            1,
            0
        )

        final_predictions = np.where(
            (rf_predictions == 1) |
            (if_predictions == 1),
            1,
            0
        )

        normal_count = np.sum(final_predictions == 0)
        anomaly_count = np.sum(final_predictions == 1)
        total_records = len(final_predictions)

        risk_score = (
            anomaly_count / total_records
        ) * 100

        if risk_score <= 20:
            risk_level = "Low"
        elif risk_score <= 50:
            risk_level = "Medium"
        else:
            risk_level = "High"

        if (
            "employee_department" in data.columns
            and anomaly_count > 0
        ):
            top_department = (
                data.loc[
                    final_predictions == 1,
                    "employee_department"
                ]
                .value_counts()
                .idxmax()
            )
        else:
            top_department = "N/A"

        st.metric("Total Records", total_records)
        st.metric("Normal Records", normal_count)
        st.metric("Anomalous Records", anomaly_count)

        st.write(
            "Risk Score:",
            round(risk_score, 2),
            "%"
        )

        st.write(
            "Risk Level:",
            risk_level
        )

        st.write(
            "Department with Most Anomalous Activity:",
            top_department
        )

        labels = ["Normal", "Anomalous"]
        values = [normal_count, anomaly_count]

        fig, ax = plt.subplots(figsize=(4, 4))

        ax.pie(
            values,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.axis("equal")

        st.pyplot(fig)

        report = pd.DataFrame({
            "Total Records": [total_records],
            "Normal Records": [normal_count],
            "Anomalous Records": [anomaly_count],
            "Risk Score (%)": [round(risk_score, 2)],
            "Risk Level": [risk_level],
            "Top Department": [top_department]
        })

        output = BytesIO()

        with pd.ExcelWriter(
            output,
            engine="openpyxl"
        ) as writer:
            report.to_excel(
                writer,
                index=False,
                sheet_name="Report"
            )

        st.download_button(
            "Download Report",
            data=output.getvalue(),
            file_name="RiskLens_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        ) 
