from scapy.all import sniff, IP, TCP, UDP
import pandas as pd
import joblib

print("Loading AI model...")
model = joblib.load('random_forest_ids_model.pkl')

label_names = {
    0: 'BENIGN', 1: 'Bot', 2: 'DDoS', 3: 'DoS GoldenEye', 4: 'DoS Hulk',
    5: 'DoS Slowhttptest', 6: 'DoS slowloris', 7: 'FTP-Patator', 8: 'Heartbleed',
    9: 'Infiltration', 10: 'PortScan', 11: 'SSH-Patator', 12: 'Web Attack Brute Force',
    13: 'Web Attack Sql Injection', 14: 'Web Attack XSS'
}

feature_columns = model.feature_names_in_

def extract_features(packet):
    if IP in packet:
        proto = packet[IP].proto
        dst_port = packet[TCP].dport if TCP in packet else (packet[UDP].dport if UDP in packet else 0)
        packet_len = len(packet)

        features = {col: 0 for col in feature_columns}
        if 'Destination Port' in features:
            features['Destination Port'] = dst_port
        if 'Flow Duration' in features:
            features['Flow Duration'] = 1
        if 'Total Fwd Packets' in features:
            features['Total Fwd Packets'] = 1
        if 'Total Length of Fwd Packets' in features:
            features['Total Length of Fwd Packets'] = packet_len
        if 'Fwd Packet Length Mean' in features:
            features['Fwd Packet Length Mean'] = packet_len
        if 'Protocol' in features:
            features['Protocol'] = proto
        return features
    return None

def analyze_packet(packet):
    features = extract_features(packet)
    if features:
        df_feat = pd.DataFrame([features])
        prediction = model.predict(df_feat)[0]
        attack = label_names[prediction]

        if attack != 'BENIGN':
            print(f"🚨 ALERT: {attack} | {packet[IP].src} -> {packet[IP].dst}")
        else:
            print(f"✅ BENIGN | {packet[IP].src} -> {packet[IP].dst} | {len(packet)} bytes")

print("🔍 Capturing 10 live packets...")
sniff(prn=analyze_packet, count=10)
print("Done!")