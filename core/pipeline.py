from core.csp_solver import MapColoringCSP
from core.heuristics_ml import MLHeuristic

def run_solver(graph, colors, use_ml=False):

    heuristic = None

    if use_ml:
        heuristic = MLHeuristic("models/heuristic_model.pkl")

    solver = MapColoringCSP(graph, colors, heuristic)

    return solver.solve()