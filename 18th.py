# astar_graph.py
import heapq
def a_star(start, goal, graph, heur):
    open_heap = [(heur[start], 0, start, None)]
    came_from = {}
    gscore = {start:0}
    closed = set()
    order = []
    while open_heap:
        f, g, node, parent = heapq.heappop(open_heap)
        if node in closed:
            continue
        closed.add(node)
        came_from[node] = parent
        order.append(node)
        if node == goal:
            path = []
            cur = node
            while cur:
                path.append(cur)
                cur = came_from[cur]
            path.reverse()
            return order, path, g
        for (nbr, w) in graph.get(node, []):
            ng = g + w
            if nbr in gscore and ng >= gscore[nbr]:
                continue
            gscore[nbr] = ng
            heapq.heappush(open_heap, (ng + heur[nbr], ng, nbr, node))
    return order, None, float('inf')

if __name__ == "__main__":
    graph = {
        'A':[('B',1),('C',4)],
        'B':[('D',3),('E',5)],
        'C':[('F',2)],
        'D':[('F',1),('E',1)],
        'E':[('F',2)],
        'F':[]
    }
    heur = {'A':5,'B':4,'C':2,'D':1,'E':1,'F':0}
    order, path, cost = a_star('A','F',graph,heur)
    print("Expansion order:", order)
    print("Path:", path)
    print("Total cost:", cost)
