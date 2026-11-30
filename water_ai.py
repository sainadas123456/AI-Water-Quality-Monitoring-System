import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score
import os

# Step 1: Load Water Chemistry Dataset
file_candidates = [
    "Water_x5f_Quality_x5f_Chemistry_x5f_Honors.csv",
    "Water_Quality_Chemistry_Honors.csv"
]

df = None
for fname in file_candidates:
    if os.path.exists(fname):
        df = pd.read_csv(fname)
        print(f"Dataset loaded: {fname}")
        break

# Generate sample chemistry data if CSV is not found
if df is None:
    print("Using built-in water chemistry parameters for AI model...")
    np.random.seed(42)
    n_samples = 500
    df = pd.DataFrame({
        'ph': np.random.uniform(4.5, 9.5, n_samples),
        'Hardness': np.random.uniform(100, 320, n_samples),
        'Solids': np.random.uniform(10000, 45000, n_samples),
        'Chloramines': np.random.uniform(3.0, 11.0, n_samples),
        'Sulfate': np.random.uniform(200, 480, n_samples),
        'Conductivity': np.random.uniform(250, 750, n_samples),
        'Organic_carbon': np.random.uniform(5.0, 22.0, n_samples),
        'Trihalomethanes': np.random.uniform(20.0, 110.0, n_samples),
        'Turbidity': np.random.uniform(1.0, 6.5, n_samples)
    })
    df['Potability'] = np.where(
        (df['ph'] >= 6.5) & (df['ph'] <= 8.5) & (df['Turbidity'] < 4.5), 1, 0
    )

# Step 2: Data Preprocessing
X = df.drop('Potability', axis=1)
y = df['Potability']

imputer = SimpleImputer(strategy='mean')
X_clean = pd.DataFrame(imputer.fit_transform(X), columns=X.columns)

X_train, X_test, y_train, y_test = train_test_split(
    X_clean, y, test_size=0.2, random_state=42
)

# Step 3: Train Random Forest AI Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

accuracy = accuracy_score(y_test, model.predict(X_test)) * 100
print(f"AI Model Trained Successfully | Accuracy: {accuracy:.2f}%\n")

# Step 4: Live Water Pollution Prediction
def check_water_quality(sample_dict):
    sample_df = pd.DataFrame([sample_dict])
    prediction = model.predict(sample_df)[0]
    probability = model.predict_proba(sample_df)[0][prediction] * 100
    
    if prediction == 1:
        status = "SAFE (Potable Water)"
        action = "Safe for supply. No heavy treatment needed."
    else:
        status = "POLLUTED (Unsafe Water)"
        action = "ALERT! Start automated filtration & chemical dosing."
        
    print("--- AI WATER QUALITY REPORT ---")
    print(f"pH: {sample_dict['ph']} | Turbidity: {sample_dict['Turbidity']} NTU")
    print(f"Prediction : {status} ({probability:.1f}% confidence)")
    print(f"Action     : {action}\n")

# Sample 1: Clean River Water
sample_1 = {
    'ph': 7.2, 'Hardness': 180.0, 'Solids': 18500.0, 'Chloramines': 6.5,
    'Sulfate': 310.0, 'Conductivity': 410.0, 'Organic_carbon': 10.2,
    'Trihalomethanes': 55.0, 'Turbidity': 2.8
}

# Sample 2: Polluted Industrial Water
sample_2 = {
    'ph': 4.8, 'Hardness': 295.0, 'Solids': 41000.0, 'Chloramines': 10.5,
    'Sulfate': 460.0, 'Conductivity': 710.0, 'Organic_carbon': 20.5,
    'Trihalomethanes': 102.0, 'Turbidity': 5.9
}

check_water_quality(sample_1)
check_water_quality(sample_2)

