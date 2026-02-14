import joblib
import numpy as np
from sklearn.ensemble import RandomForestRegressor

def train():

    X = []
    y = []

    # Dummy training (extend later)
    for degree in range(1, 10):
        X.append([degree])
        y.append(degree)

    model = RandomForestRegressor()
    model.fit(X, y)

    joblib.dump(model, "models/heuristic_model.pkl")

if __name__ == "__main__":
    train()