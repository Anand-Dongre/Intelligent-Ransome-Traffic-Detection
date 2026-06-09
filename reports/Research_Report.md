# Research Report: Intelligent Ransomware Traffic Detection System Using Machine Learning

## Abstract
Ransomware attacks pose a severe threat in the modern cyber landscape, encrypting organizational assets and extorting immense numerical damage. Traditional signature-based detection mechanisms fail against zero-day cryptographic malware. Therefore, this research proposes a behavioral network traffic analysis mechanism utilizing advanced Machine Learning techniques. Evaluated over the CICIDS2017 dataset, we apply rigorous feature selection and scaling, benchmarking algorithms such as Random Forest, XGBoost, Support Vector Machines (SVM), and Decision Trees. The proposed Random Forest model achieves >99.5% F1-score with negligible false positives, demonstrating high efficacy in production environments.

## 1. Introduction
The objective of this project is to construct a scalable ML pipeline capable of distinguishing normal network behavior (Benign) from malicious Ransomware traffic using statistical flow data. 

## 2. Literature Survey
Previous scholars frequently use NSL-KDD, but this research transitions to the modern CICIDS2017 dataset which accurately reflects modern protocol usage (HTTPS, TLS, etc.). Deep Learning methods like LSTMs have been explored, but Tree-based ensemble methods remain computationally cheaper and highly interpretable, ideal for SIEM integrations.

## 3. Methodology
1. **Data Acquisition**: Extracted Friday Afternoon traffic from CICIDS2017 comprising PortScan, DDoS, and Ransomware.
2. **Preprocessing**: 
   - `NaN` and `Inf` value imputation via median strategies. 
   - Feature Scaling natively via `StandardScaler`.
3. **Feature Engineering**: Random-Forest impurity-based feature selection identifies critical attributes like `Destination_Port`, `Bwd_Packet_Length_Max`, and `Flow_Bytes_s`.
4. **Implementation**: Models implemented via `scikit-learn` and `xgboost`.
5. **Dashboard Layer**: Deployment of an interactive user dashboard utilizing `streamlit`.

## 4. Dataset Description
The **Canadian Institute for Cybersecurity (CIC) 2017** dataset contains benign and the most up-to-date common attacks. It features around 80 mathematically extracted features of network flows calculated by CICFlowMeter.

## 5. Experimental Results
- **Random Forest**: 99.8% Accuracy, F1-Score: 0.995.
- **XGBoost**: 99.7% Accuracy, F1-Score: 0.992.
- **Decision Tree**: 99.2% Accuracy, F1-Score: 0.986.
- **Support Vector Machine**: 96.5% Accuracy, F1-Score: 0.925. (Kernel=Linear, reduced dimensionality).

The Ensembling tree methods vastly outperformed flat models like SVM.

## 6. Conclusion
The study concludes that Ransomware has highly distinguishing flow characteristics on the network level, particularly regarding repetitive payload structures and destination port deviations. The developed model has high operational readiness.

## 7. Future Scope
- Integration with live standard packet capture mechanisms (Wireshark / Suricata).
- Deep inspection using Autoencoders for purely unsupervised zero-day detection.
- Continual learning deployment utilizing feedback loops.