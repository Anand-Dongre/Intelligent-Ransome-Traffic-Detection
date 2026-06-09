# Intelligent Ransomware Traffic Detection System Using Machine Learning

## 📖 Overview
This project is an advanced Machine Learning based Network Intrusion Detection System built specifically to detect ransomware traffic. It was developed to meet the standards of a 6-month Cyber Security Research Internship. 
It leverages data scaling, dimensionality reduction, feature selection, and classification models like Random Forest, XGBoost, SVM, and Decision Trees to properly identify abnormal network patterns originating from Ransomware.

## 🚀 Features
- **Data Preprocessing**: Handles missing values, scales data, removes outliers.
- **Dimensionality Reduction**: Implements PCA for feature extraction.
- **Model Training**: Compares 4 ML algorithms for performance benchmarking.
- **Detection Dashboard**: Live Streamlit UI for uploading network logs and visualizing real-time metrics.

## 🛠️ Technology Stack
- **Language**: Python 3.11+
- **Data Science**: Pandas, NumPy, Scikit-Learn, XGBoost, Imbalanced-Learn
- **Visualization**: Matplotlib, Seaborn, Plotly
- **Interface**: Streamlit

## 🏗️ System Architecture
```mermaid
graph TD
    A[Raw PCAP Network Flows] --> B[CICFlowMeter Extractor]
    B --> C[CSV Dataset CICIDS2017]
    C --> D[Data Preprocessing]
    D --> |Imputation & Scaling| E[Feature Engineering]
    E --> |Random Forest Feature Selection| F[Model Training]
    F --> G[XGBoost / RF / SVM / Decision Tree]
    G --> H[Model Evaluation & Metrics]
    H --> I[Streamlit Dashboard / Predictor]
    I --> J[SOC Analyst Alerting]
```

## 📂 Project Structure
```text
ransomware_detection/
├── dataset/            # CICIDS2017 raw & processed datasets (.csv)
├── notebooks/          # Jupyter notebooks for EDA 
├── src/                # Modular Python source code for ML pipeline
├── models/             # Serialized joblib models
├── reports/            # Research paper, architectural diagrams, PPT text
├── results/            # Confusion matrices, ROC curves
├── requirements.txt    # Project dependencies
├── README.md           # Project configuration & overview
└── app.py              # Main Streamlit web application
```

## ⚙️ Installation Guide

1. Clone or extract the project.
2. Initialize a virtual environment (Optional but Recommended)
   ```cmd
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```cmd
   pip install -r requirements.txt
   ```
4. Run the Streamlit Dashboard:
   ```cmd
   streamlit run app.py
   ```

## 📊 Dataset Requirements
The system is built targeting network flow statistics akin to the **CICIDS2017 Dataset**. To test manually, place your `CICIDS2017.csv` data inside the `dataset/` directory.

---
*Developed as part of a Cyber Security Machine Learning Research Initiative.*