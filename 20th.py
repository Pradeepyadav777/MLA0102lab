# simulated_annealing_schedule.py
import random, math

def cost(schedule, capacity):
    # schedule: list of lists (tasks per slot)
    # penalize if a slot exceeds capacity
    c = 0
    for slot in schedule:
        if len(slot) > capacity:
            c += (len(slot)-capacity)*10
    # also prefer balanced distribution
    sizes = [len(s) for s in schedule]
    mean = sum(sizes)/len(sizes)
    c += sum((s-mean)**2 for s in sizes)
    return c

def neighbor(schedule):
    # move one random task to a random slot
    ns = [list(s) for s in schedule]
    src = random.randrange(len(ns))
    if not ns[src]:
        return ns
    task = ns[src].pop(random.randrange(len(ns[src])))
    dst = random.randrange(len(ns))
    ns[dst].append(task)
    return ns

def simulated_annealing(tasks, slots=3, capacity=3, T0=100, alpha=0.95, iters=200):
    # initial random assignment
    schedule = [[] for _ in range(slots)]
    for t in tasks:
        schedule[random.randrange(slots)].append(t)
    best = schedule
    best_cost = cost(schedule, capacity)
    T = T0
    for _ in range(iters):
        ns = neighbor(schedule)
        nc = cost(ns, capacity)
        if nc < best_cost:
            best, best_cost = ns, nc
        dE = nc - cost(schedule, capacity)
        if dE < 0 or random.random() < math.exp(-dE / T):
            schedule = ns
        T *= alpha
    return best, best_cost

if __name__ == "__main__":
    tasks = list(range(1,7))
    best, c = simulated_annealing(tasks, slots=3, capacity=2)
    print("Best schedule:", best)
    print("Cost:", c)
