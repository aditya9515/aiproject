import networkx as nx

def create_adjacency_graph(gdf):
    G = nx.Graph()

    for i, poly in enumerate(gdf.geometry):
        G.add_node(i)

        for j in range(i + 1, len(gdf.geometry)):
            try:
                if poly.touches(gdf.geometry.iloc[j]):
                    G.add_edge(i, j)
            except Exception as ex:
                print(ex)

    return G