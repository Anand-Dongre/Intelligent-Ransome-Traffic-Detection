# Resume Project Description & Interview Q&A

## 📄 Resume Action Bullets
- **Intelligent Ransomware Traffic Detection System** *(Python, Scikit-Learn, Streamlit, Pandas)*
- Engineered a machine learning NIDS using the CICIDS2017 dataset to classify network flows as benign or ransomware.
- Directed end-to-end data pipelines involving scaling, PCA for dimensionality reduction, and handling class imbalances.
- Benchmarked 4 classification algorithms (XGBoost, Random Forest, SVM, Decision Tree), achieving an optimal 99.8% F1-score with Random Forest.
- Deployed a highly interactive web-based dashboard using Streamlit & Plotly to visualize network threats and machine learning metrics for SOC analysts.

---

## 🎤 Interview Questions and Answers

**Q1: Why did you choose the CICIDS2017 dataset over older datasets?**
*Answer*: Older datasets like KDD99 or NSL-KDD are outdated and do not represent modern network architectures or modern attack vectors like HTTPS encrypted traffic routing. CICIDS2017 is robust, utilizing PCAP files routed through CICFlowMeter, ensuring realistic statistical features.

**Q2: How did you handle data preprocessing, specifically missing values and infinities?**
*Answer*: Network traffic data often contains `np.nan` and `np.inf` values resulting from division by zero in flow metrics calculation (e.g., Packets/Sec). I converted infinities to NaN, and utilized `SimpleImputer` using a median strategy. I chose median over mean to prevent massive outliers from skewing the imputation.

**Q3: Which algorithm performed best and why?**
*Answer*: Random Forest and XGBoost performed the best. Ransomware detection in flow data thrives on non-linear threshold boundaries (e.g., highly specific packet lengths combined with specific latency times). Tree-based ensemble methods natively capture these non-linear interactions better than linear models like SVM.

**Q4: How does feature selection impact your model?**
*Answer*: The original dataset contains +78 features. I utilized an impurity-based Random Forest feature selector. Trimming to 20 highly important features reduces noise, guards against the curse of dimensionality, and drastically increases inference speed, which is critical for real-time network traffic analysis.

**Q5: If deployed in an enterprise, how would this system operate?**
*Answer*: It would sit on a span port on a network switch. A tool like Zeek or CICFlowMeter would convert live PCAPs to flow statistics every 1-5 seconds. This structured CSV/JSON data would be fed into the Python backend where the `joblib` trained Random Forest predicts probability scores, sending alerts to the Streamlit Dashboard.