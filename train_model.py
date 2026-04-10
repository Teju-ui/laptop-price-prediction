import numpy as np
from sklearn.ensemble import RandomForestRegressor
import joblib

# Training data
X = np.array([
    [2.5, 8, 256],
    [3.0, 16, 512],
    [3.5, 32, 1024],
    [2.0, 4, 128]
])

y = np.array([40000, 70000, 120000, 25000])

model = RandomForestRegressor()
model.fit(X, y)

# Save model
joblib.dump(model, "rf_model.pkl")

print("Model created successfully")