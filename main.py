from src.preprocess import load_and_preprocess
from src.train import train_model
from src.visualize import plot_confusion_matrix
from src.predict import predict_machine_status
import pandas as pd
import numpy as np

DATA_PATH = "data/predictive_maintenance.csv"

# Load and preprocess
X, y, scaler, feature_names = load_and_preprocess(DATA_PATH)

# Train model
model, X_test, y_test, preds = train_model(X, y)

# Visualize evaluation
plot_confusion_matrix(y_test, preds)

# Save prediction results
results_df = pd.DataFrame({
    "Actual": y_test,
    "Predicted": preds
})
results_df.to_csv("outputs/prediction_results.csv", index=False)

# Demo healthy prediction
healthy_sample = pd.DataFrame([X_test[0]])
print("\n--- Healthy Sample Prediction ---")
predict_machine_status(healthy_sample)

# Demo failure prediction
true_positive_indices = np.where((y_test == 1) & (preds == 1))[0]

if len(true_positive_indices) > 0:
    failure_sample = pd.DataFrame([X_test[true_positive_indices[0]]])
    print("\n--- Failure Sample Prediction ---")
    predict_machine_status(failure_sample)