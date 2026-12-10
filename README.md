# AI-Based Network Intrusion Detection System (CIC-IDS2017)

## 📌 Overview
This project is a Machine Learning-based Intrusion Detection System (IDS) designed to detect malicious network traffic. Traditional signature-based IDSs fail against novel attacks; this system uses a Random Forest classifier to detect various cyberattacks based on network flow features.

## 📊 Dataset
The model is trained on the **CIC-IDS2017 dataset** (Canadian Institute for Cybersecurity). It contains over **2.8 million network records** across 15 classes (BENIGN, DDoS, PortScan, Brute Force, Web Attacks, Botnet, etc.).

## 🛠️ Tech Stack
* **Language:** Python
* **Libraries:** Pandas, Scikit-learn, NumPy, Joblib, Matplotlib
* **Dataset:** CIC-IDS2017 (2.8M rows, 79 features)

## ⚙️ Methodology
1. **Data Preprocessing:** Combined 8 CSV files, removed irrelevant columns (IPs, Timestamps), handled infinite/missing values, and encoded labels.
2. **Training:** Trained a Random Forest Classifier (50 estimators) on a 10% sample (282k rows) to ensure fast execution on standard laptops.
3. **Evaluation:** Achieved **99.77% overall accuracy** and an F1-score of 0.98 on majority attack classes.
4. **Deployment:** Built a simulated real-time detection script that processes network traffic and triggers alerts for malicious packets.

## 🚀 Results
* **Accuracy:** 99.77%
* **Top Detected Attacks:** DDoS, PortScan, DoS Hulk, FTP-Patator.
* **Top Important Features:** Destination Port, Flow Duration, Forward Packet Length.

*(Check `feature_importance.png` for the top 15 network features used by the AI).*

## 💻 How to Run
1. Download the CIC-IDS2017 dataset and place CSVs in the `Program/data` folder.
2. Install requirements: `pip install -r requirements.txt`
3. Open `task1.ipynb` and run all cells.