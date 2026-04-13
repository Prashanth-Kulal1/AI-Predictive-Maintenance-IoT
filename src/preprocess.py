import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_and_preprocess(filepath):
    df = pd.read_csv(filepath)

    # Drop non-useful/leakage columns
    df.drop(columns=[
        "UDI",
        "Product ID",
        "TWF",
        "HDF",
        "PWF",
        "OSF",
        "RNF"
    ], inplace=True)

    # Encode categorical type
    df = pd.get_dummies(df, columns=["Type"], drop_first=True)

    X = df.drop("Machine failure", axis=1)
    y = df["Machine failure"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y, scaler, X.columns