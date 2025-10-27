# beam_search.py
import heapq

def beam_search(start, goal, graph, heuristic, beam_width=2):
    level = [(heuristic(start), start, [start])]
    visited = set()
    while level:
        next_level = []
        for _, node, path in level:
            if node == goal:
                return path
            for nbr, cost in graph.get(node, []):
                if nbr in path: continue
                new_path = path + [nbr]
                heapq.heappush(next_level, (heuristic(nbr), nbr, new_path))
        # keep only best k by heuristic
        level = [heapq.heappop(next_level) for _ in range(min(beam_width, len(next_level)))]
    return None

if __name__ == "__main__":
    graph = {'S':[('A',1),('B',1)], 'A':[('C',1)], 'B':[('D',1)], 'C':[('G',1)], 'D':[('G',1)], 'G':[]}
    heur = {'S':3,'A':2,'B':2,'C':1,'D':1,'G':0}
    path = beam_search('S','G',graph,heur,beam_width=1)
    print("Beam path:", path)
