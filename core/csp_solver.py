class MapColoringCSP:

    def __init__(self, graph, colors, heuristic=None):
        self.graph = graph
        self.colors = colors
        self.heuristic = heuristic

    def is_valid(self, node, color, assignment):
        for neighbor in self.graph.neighbors(node):
            if neighbor in assignment and assignment[neighbor] == color:
                return False
        return True

    def select_variable(self, assignment):
        unassigned = [n for n in self.graph.nodes if n not in assignment]

        if self.heuristic:
            return self.heuristic.predict_variable(unassigned, self.graph)

        return unassigned[0]

    def order_colors(self, node, assignment):
        if self.heuristic:
            return self.heuristic.predict_color_order(node, self.colors)

        return self.colors

    def backtracking(self, assignment):

        if len(assignment) == len(self.graph.nodes):
            return assignment

        node = self.select_variable(assignment)

        for color in self.order_colors(node, assignment):

            if self.is_valid(node, color, assignment):
                assignment[node] = color
                result = self.backtracking(assignment)

                if result:
                    return result

                del assignment[node]

        return None

    def solve(self):
        return self.backtracking({})