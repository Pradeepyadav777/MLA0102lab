# tsp_bruteforce.py
import itertools
def tsp(dist_matrix, cities):
    start = cities[0]
    best = None
    best_cost = float('inf')
    for perm in itertools.permutations(cities[1:]):
        route = [start] + list(perm) + [start]
        cost = sum(dist_matrix[(route[i], route[i+1])] for i in range(len(route)-1))
        if cost < best_cost:
            best_cost = cost
            best = route
    return best, best_cost

if __name__ == "__main__":
    cities = ['A','B','C','D']
    d = {
        ('A','B'):10,('B','A'):10,('A','C'):15,('C','A'):15,('A','D'):20,('D','A'):20,
        ('B','C'):35,('C','B'):35,('B','D'):25,('D','B'):25,('C','D'):30,('D','C'):30
    }
    route, cost = tsp(d, cities)
    print("Best route:", route)
    print("Cost:", cost)
