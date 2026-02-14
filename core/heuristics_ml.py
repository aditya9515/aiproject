import joblib
import numpy as np

class MLHeuristic:

    def __init__(self, model_path):
        self.model = joblib.load(model_path)

    def predict_variable(self, unassigned, graph):

        features = []

        for node in unassigned:
            features.append([graph.degree[node]])

        predictions = self.model.predict(features)

        best_index = np.argmax(predictions)

        return unassigned[best_index]

    def predict_color_order(self, node, colors):
        return colors