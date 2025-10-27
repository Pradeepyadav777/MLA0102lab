# graph_coloring.py

def valid_color(node, color, assignment, graph):
    for neigh in graph.get(node, []):
        if assignment.get(neigh) == color:
            return False
    return True

def color_graph(graph, colors, assignment=None, nodes=None):
    if assignment is None:
        assignment = {}
    if nodes is None:
        nodes = list(graph.keys())
    if not nodes:
        return assignment
    node = nodes[0]
    for c in colors:
        if valid_color(node, c, assignment, graph):
            assignment[node] = c
            result = color_graph(graph, colors, assignment, nodes[1:])
            if result:
                return result
            del assignment[node]
    return None

if __name__ == "__main__":
    graph = {
        'A': ['B','C'],
        'B': ['A','C','D'],
        'C': ['A','B','D'],
        'D': ['B','C']
    }
    colors = ['Red','Green','Blue']
    assignment = color_graph(graph, colors)
    print("Coloring:", assignment)
