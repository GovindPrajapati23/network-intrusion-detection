import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="AI Intrusion Detection System", layout="wide")
st.title("🛡️ AI-Based Network Intrusion Detection System")
st.markdown("**Real-time attack detection using Random Forest trained on CIC-IDS2017**")

@st.cache_resource
def load_model():
    return joblib.load('random_forest_ids_model.pkl')

@st.cache_data
def load_data():
    return pd.read_parquet('cleaned_data.parquet')

model = load_model()
df = load_data()

st.sidebar.header("Controls")
sample_size = st.sidebar.slider("Number of packets to analyze", 10, 200, 50)
simulate = st.sidebar.button("▶️ Run Detection")

label_names = {
    0: 'BENIGN', 1: 'Bot', 2: 'DDoS', 3: 'DoS GoldenEye', 4: 'DoS Hulk',
    5: 'DoS Slowhttptest', 6: 'DoS slowloris', 7: 'FTP-Patator', 8: 'Heartbleed',
    9: 'Infiltration', 10: 'PortScan', 11: 'SSH-Patator', 12: 'Web Attack Brute Force',
    13: 'Web Attack Sql Injection', 14: 'Web Attack XSS'
}

if simulate:
    sample = df.sample(n=sample_size, random_state=42)
    features = sample.drop('Label', axis=1)
    true_labels = sample['Label'].values
    predictions = model.predict(features)

    st.subheader(f"Analyzed {sample_size} packets")

    col1, col2, col3 = st.columns(3)
    total_attacks = sum(1 for p in predictions if p != 0)
    accuracy = sum(1 for p, t in zip(predictions, true_labels) if p == t) / len(predictions) * 100

    col1.metric("Total Packets", sample_size)
    col2.metric("🚨 Attacks Detected", total_attacks)
    col3.metric("✅ Accuracy on Sample", f"{accuracy:.1f}%")

    st.divider()
    st.subheader("📋 Detection Log")

    results = []
    for i in range(len(predictions)):
        pred = predictions[i]
        actual = true_labels[i]
        results.append({
            "Packet #": i + 1,
            "Prediction": label_names[pred],
            "Actual": label_names[actual],
            "Status": "✅ BENIGN" if pred == 0 else f"🚨 {label_names[pred]}",
            "Correct": "✔️" if pred == actual else "❌"
        })

    result_df = pd.DataFrame(results)
    st.dataframe(result_df, use_container_width=True)

    st.subheader("📊 Attack Type Distribution")
    attack_counts = result_df['Prediction'].value_counts()
    st.bar_chart(attack_counts)
