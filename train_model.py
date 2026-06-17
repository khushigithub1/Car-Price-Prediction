import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# Load Dataset
df = pd.read_csv("CAR DETAILS FROM CAR DEKHO.csv")

# Feature Engineering
df['car_age'] = 2026 - df['year']
df.drop('year', axis=1, inplace=True)

# Features & Target
X = df.drop('selling_price', axis=1)
y = df['selling_price']

# Encoding
X = pd.get_dummies(
    X,
    columns=[
        'name',
        'fuel',
        'seller_type',
        'transmission',
        'owner'
    ],
    drop_first=True
)

# Train Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# Save Model
pickle.dump(model, open("model.pkl", "wb"))

# Save Columns
pickle.dump(X.columns, open("columns.pkl", "wb"))

print("Model Saved Successfully!")