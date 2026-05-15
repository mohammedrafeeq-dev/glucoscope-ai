import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

# Create directories
os.makedirs('data', exist_ok=True)
os.makedirs('model', exist_ok=True)

# Create a mock dataset based on Pima Indians Diabetes Database characteristics
np.random.seed(42)
n_samples = 768

data = {
    'Pregnancies': np.random.randint(0, 17, n_samples),
    'Glucose': np.random.randint(0, 200, n_samples),
    'BloodPressure': np.random.randint(0, 122, n_samples),
    'SkinThickness': np.random.randint(0, 99, n_samples),
    'Insulin': np.random.randint(0, 846, n_samples),
    'BMI': np.random.uniform(0, 67.1, n_samples),
    'DiabetesPedigreeFunction': np.random.uniform(0.078, 2.42, n_samples),
    'Age': np.random.randint(21, 81, n_samples),
    'Outcome': np.random.randint(0, 2, n_samples)
}

df = pd.DataFrame(data)
# Make Glucose and BMI correlated with Outcome to make it somewhat realistic
df.loc[df['Outcome'] == 1, 'Glucose'] = df.loc[df['Outcome'] == 1, 'Glucose'] + 30
df.loc[df['Outcome'] == 1, 'BMI'] = df.loc[df['Outcome'] == 1, 'BMI'] + 5

# Save dataset
df.to_csv('data/dataset.csv', index=False)

# Features and target
X = df.drop('Outcome', axis=1)
y = df['Outcome']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)

# Train Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)

# Save model and scaler
with open('model/model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('model/scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)

print("Model, scaler, and dataset generated successfully in new structure!")
