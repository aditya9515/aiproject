from fastapi import APIRouter
from utils.loader import load_india_map
from core.adjacency import create_adjacency_graph
from core.pipeline import run_solver

router = APIRouter()

@router.get("/solve")
def solve_map(use_ml: bool = False):

    gdf = load_india_map("data/india_states.shp")

    graph = create_adjacency_graph(gdf)

    colors = ["Red", "Green", "Blue"]

    solution = run_solver(graph, colors, use_ml)

    return solution