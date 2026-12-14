# AI-Based Network Intrusion Detection System (CIC-IDS2017)

## 📌 Overview
This project is a Machine Learning-based Intrusion Detection System (IDS) designed to detect malicious network traffic. Traditional signature-based IDSs fail against novel attacks; this system uses multiple ML models to detect 15 different cyberattacks based on network flow features.

##[Streamlit Dashboard](dashboard_screenshot.png)

### Live Packet Capture Output
✅ BENIGN | 172.27.194.223 -> 4.150.223.107 | 54 bytes
✅ BENIGN | 172.27.194.223 -> 4.150.223.107 | 78 bytes
🚨 ALERT: DoS Hulk

## 📊 Dataset
The model is trained on the **CIC-IDS2017 dataset** (Canadian Institute for Cybersecurity). It contains over **2.8 million network records** across 15 classes (BENIGN, DDoS, PortScan, Brute Force, Web Attacks, Botnet, etc.).

## 🛠️ Tech Stack
* **Language:** Python
* **Libraries:** Pandas, Scikit-learn, XGBoost, NumPy, Joblib, Matplotlib
* **Dataset:** CIC-IDS2017 (2.8M rows, 79 features)

## ⚙️ Methodology & Model Comparison
1. **Data Preprocessing:** Combined 8 CSV files, removed irrelevant columns (IPs, Timestamps), handled infinite/missing values, and encoded labels.
2. **Training:** Trained and compared 3 different machine learning models on a 10% sample (282k rows) to evaluate performance vs. training time.
3. **Evaluation Results:**
   * **XGBoost:** **99.86%** Accuracy (Winner)
   * **Random Forest:** **99.77%** Accuracy
   * **Neural Network (MLP):** 80.25% Accuracy
4. **Deployment:** Built a simulated real-time detection script that processes network traffic and triggers alerts for malicious packets.

## 🚀 Results
* **Best Model:** XGBoost Classifier
* **Top Detected Attacks:** DDoS, PortScan, DoS Hulk, FTP-Patator.
* **Top Important Features:** Destination Port, Flow Duration, Forward Packet Length.

*(Check `feature_importance.png` for the top 15 network features used by the AI).*

## 💻 How to Run
1. Download the CIC-IDS2017 dataset and place CSVs in the `Program/data` folder.
2. Install requirements: `pip install -r requirements.txt`
3. Open `task1.ipynb` (Main Project) or `model_comparison.ipynb` (Model Experiments) and run all cells.
