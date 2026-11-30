# 💧 AI-Powered Smart Water Quality Monitoring and Pollution Detection System

**Academic Project:** B.Sc. 3rd Year – 5th Semester (Chemistry Honours)  
**Academic Session:** 2026–2027  

---

## 📌 Project Overview
This project presents an AI-driven smart water quality monitoring and early-warning pollution detection system. By analyzing real-time physicochemical sensor parameters (**pH, Turbidity, Temperature, and Electrical Conductivity**), Machine Learning algorithms classify water safety and detect sudden contamination events.

---

## ⚙️ How AI Controls & Detects Water Pollution
1. **Multi-Parameter Pattern Recognition:** Analyzes correlations across pH, Turbidity, Temperature, and EC simultaneously instead of relying on single static thresholds.
2. **Pollution Source Identification:** Distinguishes between Industrial Chemical Waste, Domestic Sewage, Agricultural Fertilizer Runoff, and Soil Erosion based on sensor signatures.
3. **Anomaly Detection (Isolation Forest):** Flags sudden, unseen chemical spills or abnormal parameter combinations in real time.
4. **False Alarm Reduction:** Separates normal diurnal warming/seasonal shifts from true pollution events.
5. **Real-Time Early Warning & WQI:** Computes a composite **Water Quality Index (WQI)** and triggers instant alerts so authorities can act before contaminated water reaches communities.

---

## 🔄 System Working Flow
`Water Sample` ➔ `Physicochemical Sensors (pH, Turbidity, Temp, EC)` ➔ `Microcontroller (ESP32 / Arduino)` ➔ `Z-Score Normalization` ➔ `AI Model (Random Forest + Isolation Forest)` ➔ `Dashboard & Pollution Alert`

---

## 📊 Monitored Water Quality Parameters

| Parameter | Unit | Safe Drinking Range | Pollution Alert Trigger |
| :--- | :--- | :--- | :--- |
| **pH** | pH units (0–14) | 6.5 – 8.5 | < 6.0 or > 8.8 |
| **Turbidity** | NTU | < 1.0 – 5.0 NTU | > 10.0 NTU |
| **Temperature** | °C | 10 °C – 28 °C | Sudden ΔT > +3 °C |
| **Conductivity (EC)** | µS/cm | 50 – 800 µS/cm | > 1,500 µS/cm |

---

## ⚠️ Disclaimer
*This system is an educational decision-support and early-warning prototype. Certified laboratory testing is required for official drinking-water potability certification.*
