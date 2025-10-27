# uniform_cost_search.py
import heapq

def ucs(start, goal, graph):
    pq = [(0, start, None)]
    visited = {}
    parent = {}
    while pq:
        cost, node, par = heapq.heappop(pq)
        if node in visited:
            continue
        visited[node] = cost
        parent[node] = par
        if node == goal:
            path = []
            cur = node
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path, cost
        for nbr, w in graph.get(node, []):
            if nbr not in visited:
                heapq.heappush(pq, (cost + w, nbr, node))
    return None, float('inf')

if __name__ == "__main__":
    graph = {
        'A':[('B',1),('C',4)],
        'B':[('D',3),('E',5)],
        'C':[('F',2)],
        'D':[('F',1),('E',1)],
        'E':[('F',2)],
        'F':[]
    }
    path, cost = ucs('A','F',graph)
    print("Optimal path:", path)
    print("Total cost:", cost)
